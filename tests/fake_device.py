"""A fake SP530E on localhost: SPNET discovery (UDP) and SPTECH control (TCP).

It keeps the same channel-chunk layout as the real controller, so the
integration's status parsing and command building are tested end to end.
"""

from __future__ import annotations

import asyncio
from dataclasses import dataclass, field

from custom_components.banlanx_wifi import protocol as p

MAC = bytes.fromhex("aabbccddeeff")
MAC_STR = "aa:bb:cc:dd:ee:ff"
NAME = "Test strip"
MODEL_CODE = 0x4E


def build_status(channel: bytearray, on_power: int = 2, firmware: str = "V2.0.13") -> bytes:
    """Status payload as the controller sends it.

    First byte n = 1, then chunks of ``type (1 byte) | size (n + 1 bytes, big
    endian) | data``: the firmware chunk (1) and the channel chunk (3).
    """
    fw = bytearray(17)
    fw[2 : 2 + len(firmware)] = firmware.encode()
    fw[16] = on_power
    out = bytearray([1])
    for ctype, data in ((p.CHUNK_FIRMWARE, fw), (p.CHUNK_CHANNEL, channel)):
        out += bytes([ctype]) + len(data).to_bytes(2, "big") + data
    return bytes(out)


def discovery_reply(name: str = NAME) -> bytes:
    body = bytearray(5) + MAC + bytes([len(name)]) + name.encode()
    body[3] = MODEL_CODE
    return p.DISCOVERY_REPLY + bytes(body)


def default_channel() -> bytearray:
    ch = bytearray(24)
    ch[1] = 0x8E  # SPI RGBCCT
    ch[3] = 1  # power
    ch[6], ch[7] = p.MODE_STATIC_COLOR, 0x01
    ch[9], ch[10] = 200, 128
    ch[11:14] = bytes([255, 0, 0])
    ch[16], ch[17], ch[18], ch[19] = 5, 30, 1, 8
    ch[21:24] = bytes([0, 0, 255])
    return ch


@dataclass
class FakeDevice:
    channel: bytearray = field(default_factory=default_channel)
    on_power: int = 2
    commands: list[tuple[int, bytes]] = field(default_factory=list)
    udp_port: int = 0
    tcp_port: int = 0

    def apply(self, cmd: int, payload: bytes) -> None:
        self.commands.append((cmd, payload))
        ch = self.channel
        if cmd == p.CMD_POWER:
            ch[3] = payload[0]
        elif cmd == p.CMD_BRIGHTNESS:
            ch[9 if payload[0] == 0 else 10] = payload[1]
        elif cmd == p.CMD_STATIC_RGB:
            ch[11:14] = payload[:3]
            ch[9] = payload[3]
            ch[6], ch[7] = p.MODE_STATIC_COLOR, 0x01
        elif cmd == p.CMD_MODE:
            ch[6], ch[7] = payload[0], payload[1]
        elif cmd == p.CMD_SPEED:
            ch[16] = payload[0]
        elif cmd == p.CMD_LENGTH:
            ch[17] = payload[0]
        elif cmd == p.CMD_DIRECTION:
            ch[18] = payload[0]
        elif cmd == p.CMD_SENSITIVITY:
            ch[19] = payload[0]
        elif cmd == p.CMD_AUDIO_INPUT:
            ch[20] = payload[0]
        elif cmd == p.CMD_EFFECT_RGB:
            ch[21:24] = payload[:3]
        elif cmd == p.CMD_LOOP:
            ch[4] = payload[0]
        elif cmd == p.CMD_PLAY:
            ch[8] = payload[0]
        elif cmd == p.CMD_ON_POWER:
            self.on_power = payload[0]

    async def _handle_tcp(self, reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        try:
            header = await reader.readexactly(p.HEADER_SIZE)
            size = int.from_bytes(header[-2:], "big")
            payload = await reader.readexactly(size) if size else b""
            cmd = header[7]
            if cmd == p.CMD_STATUS:
                body = build_status(self.channel, self.on_power)
                writer.write(p.HEADER + bytes([cmd, 0, 0, 0]) + len(body).to_bytes(2, "big") + body)
                await writer.drain()
            else:
                self.apply(cmd, payload)
        except asyncio.IncompleteReadError:
            pass
        finally:
            writer.close()

    async def start(self) -> None:
        loop = asyncio.get_running_loop()

        class _Udp(asyncio.DatagramProtocol):
            def connection_made(self, transport):
                self.transport = transport

            def datagram_received(self, data, addr):
                if data == p.DISCOVERY_PROBE:
                    self.transport.sendto(discovery_reply(), addr)

        self._udp, _ = await loop.create_datagram_endpoint(_Udp, local_addr=("127.0.0.1", 0))
        self.udp_port = self._udp.get_extra_info("sockname")[1]
        self._tcp = await asyncio.start_server(self._handle_tcp, "127.0.0.1", 0)
        self.tcp_port = self._tcp.sockets[0].getsockname()[1]

    async def stop(self) -> None:
        self._udp.close()
        self._tcp.close()
        await self._tcp.wait_closed()
