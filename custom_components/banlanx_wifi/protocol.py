"""Local Wi-Fi protocol for BanlanX SP530E-family LED controllers.

Reverse-engineered on 2026-12-17 against SP530E firmware V2.0.13 (model code
0x4E). Two pieces:

* SPNET discovery, UDP 6454. A controller answers the probe with its model
  code, MAC and the name set in the BanlanX app. The controller's TCP control
  port stays closed until it has seen a probe, so every TCP session below is
  preceded by one.
* SPTECH control, TCP 8587. 13-byte header ``SPTECH\\0 <cmd> 0 0 0 <len:2>``
  followed by the payload. Only the status query (0x02) answers; write
  commands are fire-and-forget, so state is confirmed by re-reading status.

Command payloads match the BLE protocol of the SP6xx family (UniLED's
``banlanx_6xx``): 0x50 power, 0x51 brightness, 0x52 static RGB, 0x53 mode and
effect.
"""

from __future__ import annotations

import asyncio
from dataclasses import dataclass
import ipaddress
import socket

DISCOVERY_PORT = 6454
CONTROL_PORT = 8587
DISCOVERY_PROBE = bytes.fromhex("53704e65740000200000000002e0")
DISCOVERY_REPLY = bytes.fromhex("53704e6574000021000000000001")
HEADER = b"SPTECH\x00"
HEADER_SIZE = 13

CMD_STATUS = 0x02
CMD_ON_POWER = 0x0B
CMD_POWER = 0x50
CMD_BRIGHTNESS = 0x51
CMD_STATIC_RGB = 0x52
CMD_MODE = 0x53
CMD_SPEED = 0x54
CMD_LENGTH = 0x55
CMD_DIRECTION = 0x56
CMD_EFFECT_RGB = 0x57
CMD_LOOP = 0x58
CMD_AUDIO_INPUT = 0x59
CMD_SENSITIVITY = 0x5A
CMD_PLAY = 0x5D

# Option keys; the labels people see live in translations/*.json.
AUDIO_INPUTS = {0x00: "internal_mic", 0x01: "line_in", 0x02: "external_mic"}
ON_POWER_STATES = {0x00: "off", 0x01: "on", 0x02: "restore"}
MAX_SPEED = 10
MAX_LENGTH = 150
MAX_SENSITIVITY = 16

MODE_STATIC_COLOR = 0x01
MODE_STATIC_WHITE = 0x02
MODE_DYNAMIC_COLOR = 0x03
COLOR_MODES = (0x01, 0x03, 0x05, 0x07)

CHUNK_FIRMWARE = 1
CHUNK_CHANNEL = 3
CHUNK_NETWORK = 6


class BanlanxError(Exception):
    """Controller unreachable or answered something unexpected."""


@dataclass(frozen=True)
class Discovered:
    host: str
    mac: str
    model_code: int
    name: str | None


@dataclass(frozen=True)
class Status:
    """Decoded status.

    Offsets into the channel chunk (type 3) were mapped on 2026-12-17 by
    sending each command and diffing the chunk:
      [1] light type  [3] power  [4] loop  [6] mode  [7] effect  [8] play
      [9] colour level  [10] white level  [11..13] static RGB
      [16] speed  [17] length  [18] direction  [19] sensitivity
      [20] audio input  [21..23] effect RGB
    Firmware chunk (type 1) [16] is the power-on state.
    """

    power: bool
    mode: int
    effect: int
    brightness: int
    white_level: int
    rgb: tuple[int, int, int]
    effect_rgb: tuple[int, int, int]
    loop: bool
    play: bool
    speed: int
    length: int
    direction: bool
    sensitivity: int
    audio_input: int
    on_power: int | None
    light_type: int
    firmware: str | None


def _parse_discovery(data: bytes, host: str) -> Discovered | None:
    if not data.startswith(DISCOVERY_REPLY):
        return None
    p = data[len(DISCOVERY_REPLY) :]
    if len(p) < 12:
        return None
    name_len = p[11]
    name = p[12 : 12 + name_len].decode("utf-8", "ignore").rstrip("\x00") or None
    mac = ":".join(f"{b:02x}" for b in p[5:11])
    return Discovered(host=host, mac=mac, model_code=p[3], name=name)


class _DiscoveryProtocol(asyncio.DatagramProtocol):
    def __init__(self) -> None:
        self.found: dict[str, Discovered] = {}

    def datagram_received(self, data: bytes, addr) -> None:
        if (d := _parse_discovery(data, addr[0])) is not None:
            self.found.setdefault(d.host, d)


async def async_discover(hosts: list[str], timeout: float = 2.5) -> list[Discovered]:
    """Probe each host by unicast.

    Unicast rather than broadcast on purpose: when Home Assistant runs behind
    NAT (Docker Desktop, for example) broadcasts never reach the LAN, but
    unicast UDP and its replies do.
    """
    loop = asyncio.get_running_loop()
    transport, proto = await loop.create_datagram_endpoint(
        _DiscoveryProtocol, local_addr=("0.0.0.0", 0), family=socket.AF_INET
    )
    try:
        for _ in range(2):
            for h in hosts:
                transport.sendto(DISCOVERY_PROBE, (h, DISCOVERY_PORT))
            await asyncio.sleep(timeout / 2)
    finally:
        transport.close()
    return list(proto.found.values())


async def async_scan_subnet(network: str, timeout: float = 3.0) -> list[Discovered]:
    """Probe every address of an IPv4 network such as 192.168.1.0/24."""
    net = ipaddress.ip_network(network, strict=False)
    return await async_discover([str(h) for h in net.hosts()], timeout)


def _chunks(payload: bytes) -> dict[int, bytes]:
    if not payload:
        raise BanlanxError("empty status payload")
    lf = payload[0]
    off = 1
    out: dict[int, bytes] = {}
    while off + 2 + lf <= len(payload):
        ctype = payload[off]
        size = int.from_bytes(payload[off + 1 : off + 2 + lf], "big")
        start = off + 2 + lf
        out.setdefault(ctype, payload[start : start + size])
        off = start + size
    return out


def parse_status(payload: bytes) -> Status:
    c = _chunks(payload)
    ch = c.get(CHUNK_CHANNEL)
    if ch is None or len(ch) < 24:
        raise BanlanxError("no channel chunk in status")
    fw = c.get(CHUNK_FIRMWARE)
    firmware = fw[2:10].decode("utf-8", "ignore").strip("\x00 ") if fw and len(fw) >= 10 else None
    return Status(
        power=bool(ch[3]),
        loop=bool(ch[4]),
        mode=ch[6],
        effect=ch[7],
        play=bool(ch[8]),
        brightness=ch[9],
        white_level=ch[10],
        rgb=(ch[11], ch[12], ch[13]),
        speed=ch[16],
        length=ch[17],
        direction=bool(ch[18]),
        sensitivity=ch[19],
        audio_input=ch[20],
        effect_rgb=(ch[21], ch[22], ch[23]),
        on_power=fw[16] if fw and len(fw) > 16 else None,
        light_type=ch[1],
        firmware=firmware,
    )


class BanlanxClient:
    """One controller. Commands are serialised; the device takes one client."""

    def __init__(self, host: str, timeout: float = 4.0) -> None:
        self.host = host
        self.timeout = timeout
        self._lock = asyncio.Lock()

    async def _wake(self) -> None:
        await async_discover([self.host], timeout=0.3)

    async def _session(self, command: int, payload: bytes, want_reply: bool) -> bytes | None:
        await self._wake()
        try:
            reader, writer = await asyncio.wait_for(
                asyncio.open_connection(self.host, CONTROL_PORT), self.timeout
            )
        except (TimeoutError, OSError) as err:
            raise BanlanxError(f"connect {self.host}: {err or type(err).__name__}") from err
        try:
            writer.write(HEADER + bytes([command, 0, 0, 0]) + len(payload).to_bytes(2, "big") + payload)
            await asyncio.wait_for(writer.drain(), self.timeout)
            if not want_reply:
                # Give the controller a moment to act before the socket closes.
                await asyncio.sleep(0.15)
                return None
            header = await asyncio.wait_for(reader.readexactly(HEADER_SIZE), self.timeout)
            if not header.startswith(HEADER):
                raise BanlanxError("bad response header")
            size = int.from_bytes(header[-2:], "big")
            return await asyncio.wait_for(reader.readexactly(size), self.timeout)
        except (TimeoutError, OSError, asyncio.IncompleteReadError) as err:
            raise BanlanxError(f"{self.host}: {err or type(err).__name__}") from err
        finally:
            writer.close()
            try:
                await writer.wait_closed()
            except OSError:
                pass

    async def async_status(self) -> Status:
        async with self._lock:
            return parse_status(await self._session(CMD_STATUS, b"", True))

    async def async_send(self, *commands: tuple[int, bytes]) -> None:
        async with self._lock:
            for command, payload in commands:
                await self._session(command, payload, False)

    # Convenience builders -------------------------------------------------

    @staticmethod
    def power(on: bool) -> tuple[int, bytes]:
        return CMD_POWER, bytes([1 if on else 0])

    @staticmethod
    def brightness(level: int, color_mode: bool) -> tuple[int, bytes]:
        return CMD_BRIGHTNESS, bytes([0 if color_mode else 1, max(0, min(255, level))])

    @staticmethod
    def static_rgb(rgb: tuple[int, int, int], level: int) -> tuple[int, bytes]:
        r, g, b = (max(0, min(255, int(v))) for v in rgb)
        return CMD_STATIC_RGB, bytes([r, g, b, max(0, min(255, level))])

    @staticmethod
    def mode(mode: int, effect: int) -> tuple[int, bytes]:
        return CMD_MODE, bytes([mode, effect])

    @staticmethod
    def effect_rgb(rgb: tuple[int, int, int]) -> tuple[int, bytes]:
        return CMD_EFFECT_RGB, bytes(max(0, min(255, int(v))) for v in rgb)

    @staticmethod
    def byte(command: int, value: int) -> tuple[int, bytes]:
        return command, bytes([max(0, min(255, int(value)))])
