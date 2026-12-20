"""Mode, effect, audio input and power-on state selects."""

from __future__ import annotations

from homeassistant.components.select import SelectEntity
from homeassistant.const import EntityCategory
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from . import BanlanxConfigEntry
from .effects import EFFECTS, MODE_KEYS, SOUND_MODES, modes_for
from .entity import BanlanxEntity
from .protocol import (
    AUDIO_INPUTS,
    CMD_AUDIO_INPUT,
    CMD_ON_POWER,
    ON_POWER_STATES,
    BanlanxClient,
)


async def async_setup_entry(
    hass: HomeAssistant, entry: BanlanxConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    c = entry.runtime_data
    async_add_entities([ModeSelect(c), EffectSelect(c), AudioInputSelect(c), OnPowerSelect(c)])


class ModeSelect(BanlanxEntity, SelectEntity):
    """Light mode: static, dynamic, music-reactive or custom."""

    _attr_translation_key = "mode"
    _attr_icon = "mdi:palette"

    def __init__(self, coordinator) -> None:
        super().__init__(coordinator, "mode")
        self._attr_options = [MODE_KEYS[m] for m in modes_for(coordinator.data.light_type)]

    @property
    def current_option(self) -> str | None:
        s = self.coordinator.data
        return MODE_KEYS.get(s.mode) if s else None

    async def async_select_option(self, option: str) -> None:
        mode = next(m for m, k in MODE_KEYS.items() if k == option)
        s = self.coordinator.data
        # Keep the effect when the new mode has the same code, else take its first.
        effect = s.effect if s and s.effect in EFFECTS[mode] else next(iter(EFFECTS[mode]))
        cmds = [BanlanxClient.mode(mode, effect)]
        if s and not s.power:
            cmds.insert(0, BanlanxClient.power(True))
        await self.coordinator.async_command(*cmds)


class EffectSelect(BanlanxEntity, SelectEntity):
    """Same effects as the light's picker, for dashboards and automations."""

    _attr_translation_key = "effect"
    _attr_icon = "mdi:auto-fix"

    def __init__(self, coordinator) -> None:
        super().__init__(coordinator, "effect")

    @property
    def options(self) -> list[str]:
        s = self.coordinator.data
        return [fx.name for fx in EFFECTS.get(s.mode, {}).values()] if s else []

    @property
    def current_option(self) -> str | None:
        fx = self.current_effect
        return fx.name if fx else None

    async def async_select_option(self, option: str) -> None:
        s = self.coordinator.data
        code = next(c for c, fx in EFFECTS[s.mode].items() if fx.name == option)
        await self.coordinator.async_command(BanlanxClient.mode(s.mode, code))


class AudioInputSelect(BanlanxEntity, SelectEntity):
    """Where music-reactive modes listen: built-in mic, line in or external mic."""

    _attr_translation_key = "audio_input"
    _attr_icon = "mdi:microphone"
    _attr_entity_category = EntityCategory.CONFIG
    _attr_options = list(AUDIO_INPUTS.values())

    def __init__(self, coordinator) -> None:
        super().__init__(coordinator, "audio_input")

    @property
    def available(self) -> bool:
        s = self.coordinator.data
        return super().available and s is not None and s.mode in SOUND_MODES

    @property
    def current_option(self) -> str | None:
        s = self.coordinator.data
        return AUDIO_INPUTS.get(s.audio_input) if s else None

    async def async_select_option(self, option: str) -> None:
        code = next(c for c, k in AUDIO_INPUTS.items() if k == option)
        await self.coordinator.async_command(BanlanxClient.byte(CMD_AUDIO_INPUT, code))


class OnPowerSelect(BanlanxEntity, SelectEntity):
    """What the strip does when mains power comes back."""

    _attr_translation_key = "on_power"
    _attr_icon = "mdi:power-settings"
    _attr_entity_category = EntityCategory.CONFIG
    _attr_options = list(ON_POWER_STATES.values())

    def __init__(self, coordinator) -> None:
        super().__init__(coordinator, "on_power")

    @property
    def current_option(self) -> str | None:
        s = self.coordinator.data
        return ON_POWER_STATES.get(s.on_power) if s and s.on_power is not None else None

    async def async_select_option(self, option: str) -> None:
        code = next(c for c, k in ON_POWER_STATES.items() if k == option)
        await self.coordinator.async_command(BanlanxClient.byte(CMD_ON_POWER, code))
