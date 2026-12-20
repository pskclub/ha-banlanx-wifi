"""Config flow."""

from __future__ import annotations

from unittest.mock import patch

from homeassistant import config_entries
from homeassistant.const import CONF_HOST, CONF_MAC
from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResultType

from custom_components.banlanx_wifi.const import CONF_DEVICE, CONF_NETWORK, DOMAIN

from .fake_device import MAC_STR, NAME

SETUP = "custom_components.banlanx_wifi.async_setup_entry"


async def test_add_by_ip(hass: HomeAssistant, fake_device) -> None:
    result = await hass.config_entries.flow.async_init(DOMAIN, context={"source": config_entries.SOURCE_USER})
    assert result["type"] is FlowResultType.FORM
    assert result["step_id"] == "user"

    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {CONF_HOST: "127.0.0.1", CONF_NETWORK: "192.168.1.0/24"}
    )
    assert result["step_id"] == "pick"

    with patch(SETUP, return_value=True):
        result = await hass.config_entries.flow.async_configure(result["flow_id"], {CONF_DEVICE: MAC_STR})
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["title"] == NAME
    assert result["data"] == {CONF_HOST: "127.0.0.1", CONF_MAC: MAC_STR}
    assert result["result"].unique_id == MAC_STR


async def test_scan_network(hass: HomeAssistant, fake_device) -> None:
    result = await hass.config_entries.flow.async_init(DOMAIN, context={"source": config_entries.SOURCE_USER})
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {CONF_HOST: "", CONF_NETWORK: "127.0.0.1/30"}
    )
    assert result["step_id"] == "pick"


async def test_bad_networks(hass: HomeAssistant) -> None:
    result = await hass.config_entries.flow.async_init(DOMAIN, context={"source": config_entries.SOURCE_USER})
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {CONF_HOST: "", CONF_NETWORK: "not a network"}
    )
    assert result["errors"] == {CONF_NETWORK: "invalid_network"}
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {CONF_HOST: "", CONF_NETWORK: "10.0.0.0/16"}
    )
    assert result["errors"] == {CONF_NETWORK: "network_too_large"}


async def test_nothing_answers(hass: HomeAssistant, fake_device) -> None:
    await fake_device.stop()
    result = await hass.config_entries.flow.async_init(DOMAIN, context={"source": config_entries.SOURCE_USER})
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {CONF_HOST: "127.0.0.1", CONF_NETWORK: "192.168.1.0/24"}
    )
    assert result["errors"] == {"base": "not_found"}
    await fake_device.start()  # so the fixture can stop it again
