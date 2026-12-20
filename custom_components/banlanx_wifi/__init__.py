"""BanlanX SP530E-family LED controllers over the local Wi-Fi protocol."""

from __future__ import annotations

import asyncio
import ipaddress
import logging

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_HOST, CONF_MAC, Platform
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .const import SCAN_INTERVAL
from .protocol import BanlanxClient, BanlanxError, Status, async_scan_subnet

_LOGGER = logging.getLogger(__name__)
PLATFORMS = [Platform.LIGHT, Platform.NUMBER, Platform.SELECT, Platform.SWITCH]

type BanlanxConfigEntry = ConfigEntry[BanlanxCoordinator]


class BanlanxCoordinator(DataUpdateCoordinator[Status]):
    """Polls one controller and sends commands to it."""

    def __init__(self, hass: HomeAssistant, entry: ConfigEntry) -> None:
        super().__init__(hass, _LOGGER, name=entry.title, update_interval=SCAN_INTERVAL, config_entry=entry)
        self.entry = entry
        self.client = BanlanxClient(entry.data[CONF_HOST])
        self._failures = 0

    async def _async_update_data(self) -> Status:
        try:
            status = await self.client.async_status()
        except BanlanxError as err:
            self._failures += 1
            if self._failures >= 2 and await self._async_relocate():
                try:
                    status = await self.client.async_status()
                except BanlanxError as err2:
                    raise UpdateFailed(str(err2)) from err2
            else:
                raise UpdateFailed(str(err)) from err
        self._failures = 0
        return status

    async def async_command(self, *commands: tuple[int, bytes]) -> None:
        """Send commands, then re-read status (writes are not acknowledged)."""
        try:
            await self.client.async_send(*commands)
        except BanlanxError as err:
            raise HomeAssistantError(f"{self.entry.title}: {err}") from err
        await asyncio.sleep(0.3)
        # Refresh now rather than through the debounced request_refresh: a
        # second command within its cooldown would otherwise leave stale state.
        await self.async_refresh()

    async def _async_relocate(self) -> bool:
        """The controller got a new IP address: find its MAC again on the same /24."""
        net = ipaddress.ip_network(f"{self.client.host}/24", strict=False)
        mac = self.entry.data[CONF_MAC]
        for dev in await async_scan_subnet(str(net)):
            if dev.mac == mac and dev.host != self.client.host:
                _LOGGER.info("%s moved %s -> %s", self.entry.title, self.client.host, dev.host)
                self.client.host = dev.host
                self.hass.config_entries.async_update_entry(
                    self.entry, data={**self.entry.data, CONF_HOST: dev.host}
                )
                return True
        return False


async def async_setup_entry(hass: HomeAssistant, entry: BanlanxConfigEntry) -> bool:
    """Set up a controller from a config entry."""
    coordinator = BanlanxCoordinator(hass, entry)
    await coordinator.async_config_entry_first_refresh()
    entry.runtime_data = coordinator
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: HomeAssistant, entry: BanlanxConfigEntry) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
