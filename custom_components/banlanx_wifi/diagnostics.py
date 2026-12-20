"""Diagnostics download: decoded status, with the address and MAC hidden."""

from __future__ import annotations

from dataclasses import asdict
from typing import Any

from homeassistant.components.diagnostics import async_redact_data
from homeassistant.const import CONF_HOST, CONF_MAC
from homeassistant.core import HomeAssistant

from . import BanlanxConfigEntry

TO_REDACT = {CONF_HOST, CONF_MAC, "title", "unique_id"}


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: BanlanxConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    coordinator = entry.runtime_data
    status = coordinator.data
    return {
        "entry": async_redact_data(entry.as_dict(), TO_REDACT),
        "status": asdict(status) if status else None,
        "last_update_success": coordinator.last_update_success,
    }
