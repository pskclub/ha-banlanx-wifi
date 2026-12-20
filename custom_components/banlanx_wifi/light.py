"""Light entity for a BanlanX SP530E-family controller.

The effect list follows the current light mode (select "Mode"), so the
light's effect picker always shows the effects that mode actually has.
"""

from __future__ import annotations

from typing import Any

from homeassistant.components.light import (
    ATTR_BRIGHTNESS,
    ATTR_EFFECT,
    ATTR_RGB_COLOR,
    ATTR_WHITE,
    ColorMode,
    LightEntity,
    LightEntityFeature,
)
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from . import BanlanxConfigEntry
from .effects import EFFECTS, MODE_KEYS, WHITE_MODES
from .entity import BanlanxEntity
from .protocol import (
    MODE_DYNAMIC_COLOR,
    MODE_STATIC_COLOR,
    MODE_STATIC_WHITE,
    BanlanxClient,
)

STATIC_MODES = (MODE_STATIC_COLOR, MODE_STATIC_WHITE)


async def async_setup_entry(
    hass: HomeAssistant, entry: BanlanxConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    async_add_entities([BanlanxLight(entry.runtime_data)])


class BanlanxLight(BanlanxEntity, LightEntity):
    _attr_name = None
    _attr_supported_features = LightEntityFeature.EFFECT

    def __init__(self, coordinator) -> None:
        super().__init__(coordinator, None)
        has_white = (coordinator.data.light_type & 0x7F) != 0x06
        self._attr_supported_color_modes = {ColorMode.RGB, ColorMode.WHITE} if has_white else {ColorMode.RGB}

    @property
    def _s(self):
        return self.coordinator.data

    @property
    def is_on(self) -> bool | None:
        return self._s.power if self._s else None

    @property
    def color_mode(self) -> ColorMode:
        if self._s and self._s.mode in WHITE_MODES and ColorMode.WHITE in self._attr_supported_color_modes:
            return ColorMode.WHITE
        return ColorMode.RGB

    @property
    def brightness(self) -> int | None:
        if not self._s:
            return None
        return self._s.white_level if self._s.mode in WHITE_MODES else self._s.brightness

    @property
    def rgb_color(self) -> tuple[int, int, int] | None:
        if not self._s:
            return None
        return self._s.rgb if self._s.mode in STATIC_MODES else self._s.effect_rgb

    @property
    def effect_list(self) -> list[str]:
        mode = self._s.mode if self._s else MODE_DYNAMIC_COLOR
        return [fx.name for fx in EFFECTS.get(mode, {}).values()]

    @property
    def effect(self) -> str | None:
        fx = self.current_effect
        return fx.name if fx else None

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        s = self._s
        return {"mode": MODE_KEYS.get(s.mode, s.mode)} if s else {}

    async def async_turn_on(self, **kwargs: Any) -> None:
        s = self._s
        cmds = []
        if s is None or not s.power:
            cmds.append(BanlanxClient.power(True))
        mode = s.mode if s else MODE_STATIC_COLOR
        level = kwargs.get(ATTR_BRIGHTNESS)

        if ATTR_WHITE in kwargs:
            cmds.append(BanlanxClient.mode(MODE_STATIC_WHITE, 0x01))
            cmds.append(BanlanxClient.brightness(kwargs[ATTR_WHITE], False))
        elif ATTR_EFFECT in kwargs:
            name = kwargs[ATTR_EFFECT]
            code = next((c for c, fx in EFFECTS.get(mode, {}).items() if fx.name == name), None)
            if code is None:  # name from another mode: find the mode it belongs to
                for m, table in EFFECTS.items():
                    code = next((c for c, fx in table.items() if fx.name == name), None)
                    if code is not None:
                        mode = m
                        break
            if code is not None:
                cmds.append(BanlanxClient.mode(mode, code))
        if ATTR_RGB_COLOR in kwargs:
            rgb = kwargs[ATTR_RGB_COLOR]
            if ATTR_EFFECT in kwargs and mode not in STATIC_MODES:
                # Colour given together with an effect: tint the effect.
                cmds.append(BanlanxClient.effect_rgb(rgb))
            else:
                # Colour on its own means "this solid colour", like any other
                # light. 0x52 also switches the strip into static colour mode.
                mode = MODE_STATIC_COLOR
                fallback = s.brightness if s else 255
                cmds.append(BanlanxClient.static_rgb(rgb, level if level is not None else fallback))
        if level is not None and not (ATTR_RGB_COLOR in kwargs and mode in STATIC_MODES):
            cmds.append(BanlanxClient.brightness(level, mode not in WHITE_MODES))
        if cmds:
            await self.coordinator.async_command(*cmds)

    async def async_turn_off(self, **kwargs: Any) -> None:
        await self.coordinator.async_command(BanlanxClient.power(False))
