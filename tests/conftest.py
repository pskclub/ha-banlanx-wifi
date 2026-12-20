"""Shared fixtures."""

from __future__ import annotations

import pytest

from custom_components.banlanx_wifi import protocol

from .fake_device import FakeDevice


@pytest.fixture(autouse=True)
def auto_enable_custom_integrations(enable_custom_integrations):
    """Let Home Assistant load custom_components/banlanx_wifi."""
    return


@pytest.fixture
async def fake_device(monkeypatch, socket_enabled):
    """A fake controller on 127.0.0.1, with the protocol pointed at its ports."""
    dev = FakeDevice()
    await dev.start()
    monkeypatch.setattr(protocol, "DISCOVERY_PORT", dev.udp_port)
    monkeypatch.setattr(protocol, "CONTROL_PORT", dev.tcp_port)
    yield dev
    await dev.stop()
