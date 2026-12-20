"""Effect tables for SPI BanlanX controllers, per light mode.

Taken from UniLED's banlanx_6xx (CFG_86 / CFG_8E). Each effect carries what it
lets you adjust, so entities can tell an effect that ignores speed from one
that uses it.
"""

from __future__ import annotations

from typing import NamedTuple


class Effect(NamedTuple):
    name: str
    colorable: bool
    sizeable: bool
    directional: bool
    pausable: bool
    speedable: bool


# Light modes. Values are option keys; labels live in translations/*.json.
MODE_KEYS: dict[int, str] = {
    0x01: "static_color",
    0x02: "static_white",
    0x03: "dynamic_color",
    0x04: "dynamic_white",
    0x05: "music_color",
    0x06: "music_white",
    0x07: "custom",
}
SOUND_MODES = (0x05, 0x06)
DYNAMIC_MODES = (0x03, 0x04)

# Light type 0x86 is SPI RGB (no white channel); 0x8E is SPI RGBCCT.
WHITE_MODES = (0x02, 0x04, 0x06)

# Dynamic-colour codes missing from UniLED's table. Their names are inferred
# from the order of the colour pairs around them, not confirmed by the vendor.
INFERRED_NAMES: frozenset[tuple[int, int]] = frozenset(
    (0x03, code) for code in (0x24, 0x26, 0x2D, 0x2E, 0x31)
)

EFFECTS: dict[int, dict[int, Effect]] = {
    0x01: {
        0x01: Effect("Solid", True, False, False, False, False),
    },
    0x02: {
        0x01: Effect("Solid", True, False, False, False, False),
    },
    0x03: {
        0x01: Effect("Rainbow", False, True, True, True, True),
        0x02: Effect("Rainbow Meteor", False, True, True, False, True),
        0x03: Effect("Rainbow Comet", False, True, True, False, True),
        0x04: Effect("Rainbow Segment", False, True, True, False, True),
        0x05: Effect("Rainbow Wave", False, True, True, False, True),
        0x06: Effect("Rainbow Jump", False, False, False, False, True),
        0x07: Effect("Rainbow Stars", False, False, False, False, True),
        0x08: Effect("Rainbow Spin", False, True, False, False, True),
        0x09: Effect("Red/Yellow Fire", False, True, True, False, True),
        0x0A: Effect("Red/Purple Fire", False, True, True, False, True),
        0x0B: Effect("Green/Yellow Fire", False, True, True, False, True),
        0x0C: Effect("Green/Cyan Fire", False, True, True, False, True),
        0x0D: Effect("Blue/Purple Fire", False, True, True, False, True),
        0x0E: Effect("Blue/Cyan Fire", False, True, True, False, True),
        0x0F: Effect("Red Comet", False, True, True, True, True),
        0x10: Effect("Green Comet", False, True, True, True, True),
        0x11: Effect("Blue Comet", False, True, True, True, True),
        0x12: Effect("Yellow Comet", False, True, True, True, True),
        0x13: Effect("Cyan Comet", False, True, True, True, True),
        0x14: Effect("Purple Comet", False, True, True, True, True),
        0x15: Effect("White Comet", False, True, True, True, True),
        0x16: Effect("Red Meteor", False, True, True, False, True),
        0x17: Effect("Green Meteor", False, True, True, False, True),
        0x18: Effect("Blue Meteor", False, True, True, False, True),
        0x19: Effect("Yellow Meteor", False, True, True, False, True),
        0x1A: Effect("Cyan Meteor", False, True, True, False, True),
        0x1B: Effect("Purple Meteor", False, True, True, False, True),
        0x1C: Effect("White Meteor", False, True, True, False, True),
        0x1D: Effect("Red/Green Gradual Snake", False, True, True, True, True),
        0x1E: Effect("Red/Blue Gradual Snake", False, True, True, True, True),
        0x1F: Effect("Red/Yellow Gradual Snake", False, True, True, True, True),
        0x20: Effect("Red/Cyan Gradual Snake", False, True, True, True, True),
        0x21: Effect("Red/Purple Gradual Snake", False, True, True, True, True),
        0x22: Effect("Red/White Gradual Snake", False, True, True, True, True),
        0x23: Effect("Green/Blue Gradual Snake", False, True, True, True, True),
        0x24: Effect("Green/Yellow Gradual Snake", False, True, True, True, True),
        0x25: Effect("Green/Cyan Gradual Snake", False, True, True, True, True),
        0x26: Effect("Green/Purple Gradual Snake", False, True, True, True, True),
        0x27: Effect("Green/White Gradual Snake", False, True, True, True, True),
        0x28: Effect("Blue/Yellow Gradual Snake", False, True, True, True, True),
        0x29: Effect("Blue/Cyan Gradual Snake", False, True, True, True, True),
        0x2A: Effect("Blue/Purple Gradual Snake", False, True, True, True, True),
        0x2B: Effect("Blue/White Gradual Snake", False, True, True, True, True),
        0x2C: Effect("Yellow/Cyan Gradual Snake", False, True, True, True, True),
        0x2D: Effect("Yellow/Purple Gradual Snake", False, True, True, True, True),
        0x2E: Effect("Yellow/White Gradual Snake", False, True, True, True, True),
        0x2F: Effect("Cyan/Purple Gradual Snake", False, True, True, True, True),
        0x30: Effect("Cyan/White Gradual Snake", False, True, True, True, True),
        0x31: Effect("Purple/White Gradual Snake", False, True, True, True, True),
        0x32: Effect("Red Wave", False, True, True, True, True),
        0x33: Effect("Green Wave", False, True, True, True, True),
        0x34: Effect("Blue Wave", False, True, True, True, True),
        0x35: Effect("Yellow Wave", False, True, True, True, True),
        0x36: Effect("Cyan Wave", False, True, True, True, True),
        0x37: Effect("Purple Wave", False, True, True, True, True),
        0x38: Effect("White Wave", False, True, True, True, True),
        0x39: Effect("Red/Green Wave", False, True, True, True, True),
        0x3A: Effect("Red/Blue Wave", False, True, True, True, True),
        0x3B: Effect("Red/Yellow Wave", False, True, True, True, True),
        0x3C: Effect("Red/Cyan Wave", False, True, True, True, True),
        0x3D: Effect("Red/Purple Wave", False, True, True, True, True),
        0x3E: Effect("Red/White Wave", False, True, True, True, True),
        0x3F: Effect("Green/Blue Wave", False, True, True, True, True),
        0x40: Effect("Green/Yellow Wave", False, True, True, True, True),
        0x41: Effect("Green/Cyan Wave", False, True, True, True, True),
        0x42: Effect("Green/Purple Wave", False, True, True, True, True),
        0x43: Effect("Green/White Wave", False, True, True, True, True),
        0x44: Effect("Blue/Yellow Wave", False, True, True, True, True),
        0x45: Effect("Blue/Cyan Wave", False, True, True, True, True),
        0x46: Effect("Blue/Purple Wave", False, True, True, True, True),
        0x47: Effect("Blue/White Wave", False, True, True, True, True),
        0x48: Effect("Yellow/Cyan Wave", False, True, True, True, True),
        0x49: Effect("Yellow/Purple Wave", False, True, True, True, True),
        0x4A: Effect("Yellow/White Wave", False, True, True, True, True),
        0x4B: Effect("Cyan/Purple Wave", False, True, True, True, True),
        0x4C: Effect("Cyan/White Wave", False, True, True, True, True),
        0x4D: Effect("Purple/White Wave", False, True, True, True, True),
        0x4E: Effect("Red Stars", False, False, False, False, True),
        0x4F: Effect("Green Stars", False, False, False, False, True),
        0x50: Effect("Blue Stars", False, False, False, False, True),
        0x51: Effect("Yellow Stars", False, False, False, False, True),
        0x52: Effect("Cyan Stars", False, False, False, False, True),
        0x53: Effect("Purple Stars", False, False, False, False, True),
        0x54: Effect("White Stars", False, False, False, False, True),
        0x55: Effect("Red Background Stars", False, False, False, False, True),
        0x56: Effect("Green Background Stars", False, False, False, False, True),
        0x57: Effect("Blue Background Stars", False, False, False, False, True),
        0x58: Effect("Yellow Background Stars", False, False, False, False, True),
        0x59: Effect("Cyan Background Stars", False, False, False, False, True),
        0x5A: Effect("Purple Background Stars", False, False, False, False, True),
        0x5B: Effect("Red/White Background Stars", False, False, False, False, True),
        0x5C: Effect("Green/White Background Stars", False, False, False, False, True),
        0x5D: Effect("Blue/White Background Stars", False, False, False, False, True),
        0x5E: Effect("Yellow/White Background Stars", False, False, False, False, True),
        0x5F: Effect("Cyan/White Background Stars", False, False, False, False, True),
        0x60: Effect("Purple/White Background Stars", False, False, False, False, True),
        0x61: Effect("White/White Background Stars", False, False, False, False, True),
        0x62: Effect("Red Breath", False, False, False, False, True),
        0x63: Effect("Green Breath", False, False, False, False, True),
        0x64: Effect("Blue Breath", False, False, False, False, True),
        0x65: Effect("Yellow Breath", False, False, False, False, True),
        0x66: Effect("Cyan Breath", False, False, False, False, True),
        0x67: Effect("Purple Breath", False, False, False, False, True),
        0x68: Effect("White Breath", False, False, False, False, True),
        0x69: Effect("Red Stacking", False, True, True, True, True),
        0x6A: Effect("Green Stacking", False, True, True, True, True),
        0x6B: Effect("Blue Stacking", False, True, True, True, True),
        0x6C: Effect("Yellow Stacking", False, True, True, True, True),
        0x6D: Effect("Cyan Stacking", False, True, True, True, True),
        0x6E: Effect("Purple Stacking", False, True, True, True, True),
        0x6F: Effect("White Stacking", False, True, True, True, True),
        0x70: Effect("Full Color Stack", False, True, True, True, True),
        0x71: Effect("Red to Green Stack", False, True, True, True, True),
        0x72: Effect("Green to Blue Stack", False, True, True, True, True),
        0x73: Effect("Blue to Yellow Stack", False, True, True, True, True),
        0x74: Effect("Yellow to Cyan Stack", False, True, True, True, True),
        0x75: Effect("Cyan to Purple Stack", False, True, True, True, True),
        0x76: Effect("Purple to White Stack", False, True, True, True, True),
        0x77: Effect("Red/Blue/White Snake", False, True, True, True, True),
        0x78: Effect("Green/Yellow/White Snake", False, True, True, True, True),
        0x79: Effect("Red/Green/White Snake", False, True, True, True, True),
        0x7A: Effect("Red/Yellow Snake", False, True, True, True, True),
        0x7B: Effect("Red/White Snake", False, True, True, True, True),
        0x7C: Effect("Green/White Snake", False, True, True, True, True),
        0x7D: Effect("Red Comet Spin", False, True, False, False, True),
        0x7E: Effect("Green Comet Spin", False, True, False, False, True),
        0x7F: Effect("Blue Comet Spin", False, True, False, False, True),
        0x80: Effect("Yellow Comet Spin", False, True, False, False, True),
        0x81: Effect("Cyan Comet Spin", False, True, False, False, True),
        0x82: Effect("Purple Comet Spin", False, True, False, False, True),
        0x83: Effect("White Comet Spin", False, True, False, False, True),
        0x84: Effect("Red Dot Spin", False, True, False, False, True),
        0x85: Effect("Green Dot Spin", False, True, False, False, True),
        0x86: Effect("Blue Dot Spin", False, True, False, False, True),
        0x87: Effect("Yellow Dot Spin", False, True, False, False, True),
        0x88: Effect("Cyan Dot Spin", False, True, False, False, True),
        0x89: Effect("Purple Dot Spin", False, True, False, False, True),
        0x8A: Effect("White Dot Spin", False, True, False, False, True),
        0x8B: Effect("Red Segment Spin", False, True, False, True, True),
        0x8C: Effect("Green Segment Spin", False, True, False, True, True),
        0x8D: Effect("Blue Segment Spin", False, True, False, True, True),
        0x8E: Effect("Yellow Segment Spin", False, True, False, True, True),
        0x8F: Effect("Cyan Segment Spin", False, True, False, True, True),
        0x90: Effect("Purple Segment Spin", False, True, False, True, True),
        0x91: Effect("White Segment Spin", False, True, False, True, True),
        0x92: Effect("Gradient", False, False, False, False, True),
    },
    0x04: {
        0x01: Effect("White Color Breath", True, False, True, False, True),
        0x02: Effect("White Color Stars", True, False, True, False, True),
        0x03: Effect("White Color Meteor", True, True, True, False, True),
        0x04: Effect("White Color Comet Spin", True, True, True, False, True),
        0x05: Effect("White Color Dot Spin", True, True, True, True, True),
        0x06: Effect("White Color Segment Spin", True, True, True, True, True),
        0x07: Effect("White Color Chasing Dots", True, True, True, True, True),
        0x08: Effect("White Color Comet", True, True, True, True, True),
        0x09: Effect("White Color Wave", True, True, True, True, True),
        0x0A: Effect("White Color Stacking", True, True, True, False, True),
    },
    0x05: {
        0x01: Effect("Sound - Full Color Rhythm Spectrum", False, False, False, False, False),
        0x02: Effect("Sound - Single Color Rhythm Spectrum", True, False, False, False, False),
        0x03: Effect("Sound - Full Color Rhythm Stars", False, False, False, False, False),
        0x04: Effect("Sound - Single Color Rhythm Stars", True, False, False, False, False),
        0x05: Effect("Sound - Gradient Energy", False, True, False, False, False),
        0x06: Effect("Sound - Single Color Energy", True, True, False, False, False),
        0x07: Effect("Sound - Gradient Pulse", False, False, False, False, False),
        0x08: Effect("Sound - Single Color Pulse", True, False, False, False, False),
        0x09: Effect("Sound - Full Color Ejection Forward", False, True, False, False, False),
        0x0A: Effect("Sound - Single Color Ejection Forward", True, True, False, False, False),
        0x0B: Effect("Sound - Full Color Ejection Backward", False, True, False, False, False),
        0x0C: Effect("Sound - Single Color Ejection Backward", True, True, False, False, False),
        0x0D: Effect("Sound - Full Color VuMeter", False, True, False, False, False),
        0x0E: Effect("Sound - Single Color VuMeter", True, True, False, False, False),
        0x0F: Effect("Sound - Love & Peace", False, False, False, False, False),
        0x10: Effect("Sound - Christmas", False, False, False, False, False),
        0x11: Effect("Sound - Heartbeat", False, False, False, False, False),
        0x12: Effect("Sound - Party", False, False, False, False, False),
    },
    0x06: {
        0x01: Effect("Sound - White Color Music Blink", True, False, False, False, False),
        0x02: Effect("Sound - White Color Music Force", True, True, False, False, False),
        0x03: Effect("Sound - White Color Music Hits", True, False, False, False, False),
        0x04: Effect("Sound - White Color Music Eject Forward", True, False, True, False, False),
        0x05: Effect("Sound - White Color Music Eject Backward", True, False, True, False, False),
    },
    0x07: {
        0x01: Effect("Static", False, False, False, False, False),
        0x02: Effect("Chase Forward", False, False, False, False, True),
        0x03: Effect("Chase Backward", False, False, False, False, True),
        0x04: Effect("Chase Middle to Out", False, False, False, False, True),
        0x05: Effect("Chase Out to Middle", False, False, False, False, True),
        0x06: Effect("Twinkle", False, False, False, False, True),
        0x07: Effect("Fade", False, False, False, False, True),
        0x08: Effect("Comet Forward", False, False, False, False, True),
        0x09: Effect("Comet Backward", False, False, False, False, True),
        0x0A: Effect("Comet Middle to Out", False, False, False, False, True),
        0x0B: Effect("Comet Out to Middle", False, False, False, False, True),
        0x0C: Effect("Wave Forward", False, False, False, False, True),
        0x0D: Effect("Wave Backward", False, False, False, False, True),
        0x0E: Effect("Wave Middle to Out", False, False, False, False, True),
        0x0F: Effect("Wave Out to Middle", False, False, False, False, True),
        0x10: Effect("Strobe", False, False, False, False, True),
        0x11: Effect("Solid Fade", False, False, False, False, True),
        0x12: Effect("Full Strobe", False, False, False, False, True),
    },
}


def modes_for(light_type: int) -> list[int]:
    """Modes a controller with this light type offers."""
    if light_type & 0x7F == 0x06:  # SPI RGB
        return [m for m in EFFECTS if m not in WHITE_MODES]
    return list(EFFECTS)


def effect_for(mode: int, code: int) -> Effect | None:
    return EFFECTS.get(mode, {}).get(code)
