"""Config flow: scan the LAN by unicast, or take an IP address."""

from __future__ import annotations

import ipaddress
import logging
from typing import Any

from homeassistant.components import network
from homeassistant.config_entries import ConfigFlow, ConfigFlowResult
from homeassistant.const import CONF_HOST, CONF_MAC
import voluptuous as vol

from .const import CONF_DEVICE, CONF_NETWORK, DEFAULT_NETWORK, DOMAIN, MAX_SCAN_HOSTS
from .protocol import Discovered, async_discover, async_scan_subnet

_LOGGER = logging.getLogger(__name__)


class BanlanxConfigFlow(ConfigFlow, domain=DOMAIN):
    """Add a BanlanX controller.

    Discovery is unicast on purpose: a broadcast never leaves a Home Assistant
    that runs behind NAT (Docker Desktop on macOS or Windows, for example),
    but unicast UDP and its replies do. So the user names a network and every
    address in it gets a probe.
    """

    VERSION = 1

    def __init__(self) -> None:
        self._found: dict[str, Discovered] = {}

    async def _async_default_network(self) -> str:
        try:
            ip = await network.async_get_source_ip(self.hass)
            return str(ipaddress.ip_network(f"{ip}/24", strict=False))
        except Exception:  # noqa: BLE001 - only a form default
            _LOGGER.debug("Could not work out the local network", exc_info=True)
            return DEFAULT_NETWORK

    async def async_step_user(self, user_input: dict[str, Any] | None = None) -> ConfigFlowResult:
        """Ask for an IP address or a network to scan."""
        errors: dict[str, str] = {}
        if user_input is not None:
            host = (user_input.get(CONF_HOST) or "").strip()
            found: list[Discovered] | None = None
            if host:
                found = await async_discover([host], timeout=2.0)
            else:
                try:
                    net = ipaddress.ip_network(user_input[CONF_NETWORK].strip(), strict=False)
                except ValueError:
                    errors[CONF_NETWORK] = "invalid_network"
                else:
                    if net.version != 4:
                        errors[CONF_NETWORK] = "invalid_network"
                    elif net.num_addresses - 2 > MAX_SCAN_HOSTS:
                        errors[CONF_NETWORK] = "network_too_large"
                    else:
                        found = await async_scan_subnet(str(net))
            if found is not None:
                configured = {e.unique_id for e in self._async_current_entries()}
                self._found = {d.mac: d for d in found if d.mac not in configured}
                if self._found:
                    return await self.async_step_pick()
                errors["base"] = "not_found"
            default_network = user_input.get(CONF_NETWORK, DEFAULT_NETWORK)
        else:
            default_network = await self._async_default_network()

        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema(
                {
                    vol.Optional(CONF_HOST, default=""): str,
                    vol.Required(CONF_NETWORK, default=default_network): str,
                }
            ),
            errors=errors,
        )

    async def async_step_pick(self, user_input: dict[str, Any] | None = None) -> ConfigFlowResult:
        """Pick one of the controllers that answered."""
        if user_input is not None:
            dev = self._found[user_input[CONF_DEVICE]]
            await self.async_set_unique_id(dev.mac)
            self._abort_if_unique_id_configured(updates={CONF_HOST: dev.host})
            return self.async_create_entry(
                title=dev.name or dev.mac,
                data={CONF_HOST: dev.host, CONF_MAC: dev.mac},
            )
        options = {mac: f"{d.name or mac} ({d.host})" for mac, d in self._found.items()}
        return self.async_show_form(
            step_id="pick",
            data_schema=vol.Schema({vol.Required(CONF_DEVICE): vol.In(options)}),
        )
