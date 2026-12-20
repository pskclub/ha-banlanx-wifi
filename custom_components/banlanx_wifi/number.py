"""Effect speed, effect length and microphone sensitivity."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from homeassistant.components.number import NumberEntity, NumberMode
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from . import BanlanxConfigEntry
from .effects import SOUND_MODES
from .entity import BanlanxEntity
from .protocol import (
    CMD_LENGTH,
    CMD_SENSITIVITY,
    CMD_SPEED,
    MAX_LENGTH,
    MAX_SENSITIVITY,
    MAX_SPEED,
    BanlanxClient,
    Status,
)


@dataclass(frozen=True)
class _Desc:
    key: str  # also the translation key
    icon: str
    command: int
    maximum: int
    value: Callable[[Status], int]
    # Whether the current effect uses this setting at all.
    applies: Callable[[Status, object], bool]


DESCRIPTIONS = (
    _Desc(
        "speed",
        "mdi:speedometer",
        CMD_SPEED,
        MAX_SPEED,
        lambda s: s.speed,
        lambda s, fx: fx is not None and fx.speedable,
    ),
    _Desc(
        "length",
        "mdi:arrow-expand-horizontal",
        CMD_LENGTH,
        MAX_LENGTH,
        lambda s: s.length,
        lambda s, fx: fx is not None and fx.sizeable,
    ),
    _Desc(
        "sensitivity",
        "mdi:microphone-settings",
        CMD_SENSITIVITY,
        MAX_SENSITIVITY,
        lambda s: s.sensitivity,
        lambda s, fx: s.mode in SOUND_MODES,
    ),
)


async def async_setup_entry(
    hass: HomeAssistant, entry: BanlanxConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    async_add_entities(BanlanxNumber(entry.runtime_data, d) for d in DESCRIPTIONS)


class BanlanxNumber(BanlanxEntity, NumberEntity):
    _attr_native_min_value = 1
    _attr_native_step = 1
    _attr_mode = NumberMode.SLIDER

    def __init__(self, coordinator, desc: _Desc) -> None:
        super().__init__(coordinator, desc.key)
        self._d = desc
        self._attr_translation_key = desc.key
        self._attr_icon = desc.icon
        self._attr_native_max_value = desc.maximum

    @property
    def available(self) -> bool:
        s = self.coordinator.data
        return super().available and s is not None and self._d.applies(s, self.current_effect)

    @property
    def native_value(self) -> int | None:
        s = self.coordinator.data
        return self._d.value(s) if s else None

    async def async_set_native_value(self, value: float) -> None:
        await self.coordinator.async_command(BanlanxClient.byte(self._d.command, int(value)))
