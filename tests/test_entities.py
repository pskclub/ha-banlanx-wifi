"""Set up a controller and drive its entities against the fake device."""

from __future__ import annotations

from homeassistant.const import CONF_HOST, CONF_MAC, STATE_ON
from homeassistant.core import HomeAssistant
from homeassistant.helpers import entity_registry as er
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.banlanx_wifi import protocol as p
from custom_components.banlanx_wifi.const import DOMAIN

from .fake_device import MAC_STR


async def _setup(hass: HomeAssistant) -> MockConfigEntry:
    entry = MockConfigEntry(
        domain=DOMAIN,
        title="Desk",
        unique_id=MAC_STR,
        data={CONF_HOST: "127.0.0.1", CONF_MAC: MAC_STR},
    )
    entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()
    return entry


def _entity_id(hass: HomeAssistant, platform: str, key: str | None) -> str:
    uid = MAC_STR if key is None else f"{MAC_STR}_{key}"
    entity_id = er.async_get(hass).async_get_entity_id(platform, DOMAIN, uid)
    assert entity_id, (platform, key)
    return entity_id


async def test_entities_created(hass: HomeAssistant, fake_device) -> None:
    await _setup(hass)
    light = hass.states.get(_entity_id(hass, "light", None))
    assert light.state == STATE_ON
    assert light.attributes["rgb_color"] == (255, 0, 0)
    assert light.attributes["mode"] == "static_color"
    assert "Rainbow" in light.attributes["effect_list"] or light.attributes["effect_list"] == ["Solid"]
    mode = hass.states.get(_entity_id(hass, "select", "mode"))
    assert mode.state == "static_color"
    assert "music_white" in mode.attributes["options"]
    on_power = hass.states.get(_entity_id(hass, "select", "on_power"))
    assert on_power.state == "restore"
    for key in ("speed", "length", "sensitivity"):
        _entity_id(hass, "number", key)
    for key in ("direction", "loop", "play"):
        _entity_id(hass, "switch", key)


async def test_light_color_and_effect(hass: HomeAssistant, fake_device) -> None:
    await _setup(hass)
    light = _entity_id(hass, "light", None)

    await hass.services.async_call(
        "light",
        "turn_on",
        {"entity_id": light, "rgb_color": [0, 255, 0], "brightness": 100},
        blocking=True,
    )
    assert (p.CMD_STATIC_RGB, bytes([0, 255, 0, 100])) in fake_device.commands

    await hass.services.async_call(
        "light",
        "turn_on",
        {"entity_id": light, "effect": "Rainbow Comet"},
        blocking=True,
    )
    assert fake_device.commands[-1] == (p.CMD_MODE, bytes([p.MODE_DYNAMIC_COLOR, 0x03]))
    await hass.async_block_till_done()
    state = hass.states.get(light)
    assert state.attributes["effect"] == "Rainbow Comet"
    assert state.attributes["mode"] == "dynamic_color"

    await hass.services.async_call("light", "turn_off", {"entity_id": light}, blocking=True)
    assert fake_device.commands[-1] == (p.CMD_POWER, b"\x00")


async def test_mode_select(hass: HomeAssistant, fake_device) -> None:
    await _setup(hass)
    await hass.services.async_call(
        "select",
        "select_option",
        {"entity_id": _entity_id(hass, "select", "mode"), "option": "music_color"},
        blocking=True,
    )
    assert fake_device.commands[-1] == (p.CMD_MODE, bytes([0x05, 0x01]))


async def test_unload(hass: HomeAssistant, fake_device) -> None:
    entry = await _setup(hass)
    assert await hass.config_entries.async_unload(entry.entry_id)
