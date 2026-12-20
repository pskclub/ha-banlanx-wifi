"""Shared base for every BanlanX entity: one device per controller."""

from __future__ import annotations

from homeassistant.const import CONF_MAC
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from . import BanlanxCoordinator
from .const import DOMAIN
from .effects import Effect, effect_for


class BanlanxEntity(CoordinatorEntity[BanlanxCoordinator]):
    _attr_has_entity_name = True

    def __init__(self, coordinator: BanlanxCoordinator, key: str | None) -> None:
        super().__init__(coordinator)
        mac = coordinator.entry.data[CONF_MAC]
        self._attr_unique_id = mac if key is None else f"{mac}_{key}"
        status = coordinator.data
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, mac)},
            connections={(dr.CONNECTION_NETWORK_MAC, mac)},
            manufacturer="BanlanX",
            model="SP530E",
            name=coordinator.entry.title,
            sw_version=status.firmware if status else None,
        )

    @property
    def current_effect(self) -> Effect | None:
        s = self.coordinator.data
        return effect_for(s.mode, s.effect) if s else None
