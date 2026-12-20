"""Protocol: status parsing, discovery parsing, command payloads, a live round trip."""

from __future__ import annotations

import pytest

from custom_components.banlanx_wifi import protocol as p
from custom_components.banlanx_wifi.effects import EFFECTS, MODE_KEYS, modes_for

from .fake_device import MAC_STR, NAME, build_status, default_channel, discovery_reply


def test_parse_status_fields() -> None:
    s = p.parse_status(build_status(default_channel(), on_power=1))
    assert s.power is True
    assert s.mode == p.MODE_STATIC_COLOR
    assert s.brightness == 200
    assert s.white_level == 128
    assert s.rgb == (255, 0, 0)
    assert s.effect_rgb == (0, 0, 255)
    assert (s.speed, s.length, s.direction, s.sensitivity) == (5, 30, True, 8)
    assert s.on_power == 1
    assert s.firmware == "V2.0.13"
    assert s.light_type == 0x8E


def test_parse_status_without_channel_chunk() -> None:
    with pytest.raises(p.BanlanxError):
        p.parse_status(bytes([1, p.CHUNK_FIRMWARE, 2, 0, 0]))
    with pytest.raises(p.BanlanxError):
        p.parse_status(b"")


def test_parse_discovery() -> None:
    d = p._parse_discovery(discovery_reply(), "10.0.0.5")
    assert d == p.Discovered(host="10.0.0.5", mac=MAC_STR, model_code=0x4E, name=NAME)
    assert p._parse_discovery(b"something else", "10.0.0.5") is None


@pytest.mark.parametrize(
    ("built", "expected"),
    [
        (p.BanlanxClient.power(True), (0x50, b"\x01")),
        (p.BanlanxClient.brightness(300, True), (0x51, b"\x00\xff")),
        (p.BanlanxClient.brightness(-5, False), (0x51, b"\x01\x00")),
        (p.BanlanxClient.static_rgb((1, 2, 3), 4), (0x52, b"\x01\x02\x03\x04")),
        (p.BanlanxClient.mode(3, 0x10), (0x53, b"\x03\x10")),
        (p.BanlanxClient.effect_rgb((9, 8, 7)), (0x57, b"\x09\x08\x07")),
        (p.BanlanxClient.byte(p.CMD_SPEED, 11.7), (0x54, b"\x0b")),
    ],
)
def test_command_payloads(built, expected) -> None:
    assert built == expected


def test_effect_tables_are_consistent() -> None:
    assert set(EFFECTS) == set(MODE_KEYS)
    for table in EFFECTS.values():
        names = [fx.name for fx in table.values()]
        assert len(names) == len(set(names))
    assert 0x02 not in modes_for(0x86)  # SPI RGB has no white modes
    assert 0x02 in modes_for(0x8E)


async def test_round_trip(fake_device) -> None:
    found = await p.async_discover(["127.0.0.1"], timeout=0.4)
    assert [d.mac for d in found] == [MAC_STR]

    client = p.BanlanxClient("127.0.0.1", timeout=2)
    await client.async_send(p.BanlanxClient.power(False), p.BanlanxClient.mode(3, 0x05))
    status = await client.async_status()
    assert status.power is False
    assert (status.mode, status.effect) == (3, 0x05)


async def test_unreachable_raises(socket_enabled) -> None:
    client = p.BanlanxClient("127.0.0.1", timeout=0.5)
    p_port = p.CONTROL_PORT
    try:
        p.CONTROL_PORT = 9  # discard port: nothing listens here
        with pytest.raises(p.BanlanxError):
            await client.async_status()
    finally:
        p.CONTROL_PORT = p_port


def test_effects_doc_is_current() -> None:
    """docs/EFFECTS.md must match effects.py; run scripts/gen_effects_doc.py."""
    import importlib.util
    from pathlib import Path

    root = Path(__file__).resolve().parent.parent
    spec = importlib.util.spec_from_file_location("gen", root / "scripts/gen_effects_doc.py")
    gen = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gen)
    assert (root / "docs/EFFECTS.md").read_text() == gen.render()
