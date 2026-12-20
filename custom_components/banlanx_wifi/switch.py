"""Effect direction, auto-loop and play/pause."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from homeassistant.components.switch import SwitchEntity
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from . import BanlanxConfigEntry
from .effects import DYNAMIC_MODES
from .entity import BanlanxEntity
from .protocol import CMD_DIRECTION, CMD_LOOP, CMD_PLAY, BanlanxClient, Status


@dataclass(frozen=True)
class _Desc:
    key: str  # also the translation key
    icon: str
    command: int
    value: Callable[[Status], bool]
    applies: Callable[[Status, object], bool]


DESCRIPTIONS = (
    _Desc(
        "direction",
        "mdi:swap-horizontal",
        CMD_DIRECTION,
        lambda s: not s.direction,
        lambda s, fx: fx is not None and fx.directional,
    ),
    _Desc("loop", "mdi:repeat", CMD_LOOP, lambda s: s.loop, lambda s, fx: s.mode in DYNAMIC_MODES),
    _Desc("play", "mdi:play-pause", CMD_PLAY, lambda s: s.play, lambda s, fx: fx is not None and fx.pausable),
)


async def async_setup_entry(
    hass: HomeAssistant, entry: BanlanxConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    async_add_entities(BanlanxSwitch(entry.runtime_data, d) for d in DESCRIPTIONS)


class BanlanxSwitch(BanlanxEntity, SwitchEntity):
    def __init__(self, coordinator, desc: _Desc) -> None:
        super().__init__(coordinator, desc.key)
        self._d = desc
        self._attr_translation_key = desc.key
        self._attr_icon = desc.icon

    @property
    def available(self) -> bool:
        s = self.coordinator.data
        return super().available and s is not None and self._d.applies(s, self.current_effect)

    @property
    def is_on(self) -> bool | None:
        s = self.coordinator.data
        return self._d.value(s) if s else None

    async def _set(self, on: bool) -> None:
        # Direction is stored as 1 = forward; the switch shows "reverse".
        raw = (not on) if self._d.key == "direction" else on
        await self.coordinator.async_command(BanlanxClient.byte(self._d.command, int(raw)))

    async def async_turn_on(self, **kwargs: Any) -> None:
        await self._set(True)

    async def async_turn_off(self, **kwargs: Any) -> None:
        await self._set(False)
