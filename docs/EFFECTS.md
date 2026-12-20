# Effects

Every effect the integration knows, by light mode. **Code** is the byte sent in
command `0x53` (see [PROTOCOL.md](PROTOCOL.md)). The other columns say which
controls the effect uses; the matching entities are only available while the
current effect uses them.

- **Color**: the effect can be tinted (`light.turn_on` with `effect` and `rgb_color`).
- **Length**: the *Effect length* number.
- **Direction**: the *Reverse direction* switch.
- **Pause**: the *Play effect* switch.
- **Speed**: the *Effect speed* number.

Names come from the BanlanX tables in [UniLED](https://github.com/monty68/uniled).
Names marked *(inferred)* fill gaps in those tables and are a best guess. If an
effect looks different from its name on your strip, please open an issue.

Total: 199 effects.

## Static color (`static_color`, mode `0x01`)

| Code | Effect | Color | Length | Direction | Pause | Speed |
|---|---|:-:|:-:|:-:|:-:|:-:|
| `0x01` | Solid | ✓ |  |  |  |  |

## Static white (`static_white`, mode `0x02`)

| Code | Effect | Color | Length | Direction | Pause | Speed |
|---|---|:-:|:-:|:-:|:-:|:-:|
| `0x01` | Solid | ✓ |  |  |  |  |

## Dynamic color (`dynamic_color`, mode `0x03`)

| Code | Effect | Color | Length | Direction | Pause | Speed |
|---|---|:-:|:-:|:-:|:-:|:-:|
| `0x01` | Rainbow |  | ✓ | ✓ | ✓ | ✓ |
| `0x02` | Rainbow Meteor |  | ✓ | ✓ |  | ✓ |
| `0x03` | Rainbow Comet |  | ✓ | ✓ |  | ✓ |
| `0x04` | Rainbow Segment |  | ✓ | ✓ |  | ✓ |
| `0x05` | Rainbow Wave |  | ✓ | ✓ |  | ✓ |
| `0x06` | Rainbow Jump |  |  |  |  | ✓ |
| `0x07` | Rainbow Stars |  |  |  |  | ✓ |
| `0x08` | Rainbow Spin |  | ✓ |  |  | ✓ |
| `0x09` | Red/Yellow Fire |  | ✓ | ✓ |  | ✓ |
| `0x0A` | Red/Purple Fire |  | ✓ | ✓ |  | ✓ |
| `0x0B` | Green/Yellow Fire |  | ✓ | ✓ |  | ✓ |
| `0x0C` | Green/Cyan Fire |  | ✓ | ✓ |  | ✓ |
| `0x0D` | Blue/Purple Fire |  | ✓ | ✓ |  | ✓ |
| `0x0E` | Blue/Cyan Fire |  | ✓ | ✓ |  | ✓ |
| `0x0F` | Red Comet |  | ✓ | ✓ | ✓ | ✓ |
| `0x10` | Green Comet |  | ✓ | ✓ | ✓ | ✓ |
| `0x11` | Blue Comet |  | ✓ | ✓ | ✓ | ✓ |
| `0x12` | Yellow Comet |  | ✓ | ✓ | ✓ | ✓ |
| `0x13` | Cyan Comet |  | ✓ | ✓ | ✓ | ✓ |
| `0x14` | Purple Comet |  | ✓ | ✓ | ✓ | ✓ |
| `0x15` | White Comet |  | ✓ | ✓ | ✓ | ✓ |
| `0x16` | Red Meteor |  | ✓ | ✓ |  | ✓ |
| `0x17` | Green Meteor |  | ✓ | ✓ |  | ✓ |
| `0x18` | Blue Meteor |  | ✓ | ✓ |  | ✓ |
| `0x19` | Yellow Meteor |  | ✓ | ✓ |  | ✓ |
| `0x1A` | Cyan Meteor |  | ✓ | ✓ |  | ✓ |
| `0x1B` | Purple Meteor |  | ✓ | ✓ |  | ✓ |
| `0x1C` | White Meteor |  | ✓ | ✓ |  | ✓ |
| `0x1D` | Red/Green Gradual Snake |  | ✓ | ✓ | ✓ | ✓ |
| `0x1E` | Red/Blue Gradual Snake |  | ✓ | ✓ | ✓ | ✓ |
| `0x1F` | Red/Yellow Gradual Snake |  | ✓ | ✓ | ✓ | ✓ |
| `0x20` | Red/Cyan Gradual Snake |  | ✓ | ✓ | ✓ | ✓ |
| `0x21` | Red/Purple Gradual Snake |  | ✓ | ✓ | ✓ | ✓ |
| `0x22` | Red/White Gradual Snake |  | ✓ | ✓ | ✓ | ✓ |
| `0x23` | Green/Blue Gradual Snake |  | ✓ | ✓ | ✓ | ✓ |
| `0x24` | Green/Yellow Gradual Snake *(inferred)* |  | ✓ | ✓ | ✓ | ✓ |
| `0x25` | Green/Cyan Gradual Snake |  | ✓ | ✓ | ✓ | ✓ |
| `0x26` | Green/Purple Gradual Snake *(inferred)* |  | ✓ | ✓ | ✓ | ✓ |
| `0x27` | Green/White Gradual Snake |  | ✓ | ✓ | ✓ | ✓ |
| `0x28` | Blue/Yellow Gradual Snake |  | ✓ | ✓ | ✓ | ✓ |
| `0x29` | Blue/Cyan Gradual Snake |  | ✓ | ✓ | ✓ | ✓ |
| `0x2A` | Blue/Purple Gradual Snake |  | ✓ | ✓ | ✓ | ✓ |
| `0x2B` | Blue/White Gradual Snake |  | ✓ | ✓ | ✓ | ✓ |
| `0x2C` | Yellow/Cyan Gradual Snake |  | ✓ | ✓ | ✓ | ✓ |
| `0x2D` | Yellow/Purple Gradual Snake *(inferred)* |  | ✓ | ✓ | ✓ | ✓ |
| `0x2E` | Yellow/White Gradual Snake *(inferred)* |  | ✓ | ✓ | ✓ | ✓ |
| `0x2F` | Cyan/Purple Gradual Snake |  | ✓ | ✓ | ✓ | ✓ |
| `0x30` | Cyan/White Gradual Snake |  | ✓ | ✓ | ✓ | ✓ |
| `0x31` | Purple/White Gradual Snake *(inferred)* |  | ✓ | ✓ | ✓ | ✓ |
| `0x32` | Red Wave |  | ✓ | ✓ | ✓ | ✓ |
| `0x33` | Green Wave |  | ✓ | ✓ | ✓ | ✓ |
| `0x34` | Blue Wave |  | ✓ | ✓ | ✓ | ✓ |
| `0x35` | Yellow Wave |  | ✓ | ✓ | ✓ | ✓ |
| `0x36` | Cyan Wave |  | ✓ | ✓ | ✓ | ✓ |
| `0x37` | Purple Wave |  | ✓ | ✓ | ✓ | ✓ |
| `0x38` | White Wave |  | ✓ | ✓ | ✓ | ✓ |
| `0x39` | Red/Green Wave |  | ✓ | ✓ | ✓ | ✓ |
| `0x3A` | Red/Blue Wave |  | ✓ | ✓ | ✓ | ✓ |
| `0x3B` | Red/Yellow Wave |  | ✓ | ✓ | ✓ | ✓ |
| `0x3C` | Red/Cyan Wave |  | ✓ | ✓ | ✓ | ✓ |
| `0x3D` | Red/Purple Wave |  | ✓ | ✓ | ✓ | ✓ |
| `0x3E` | Red/White Wave |  | ✓ | ✓ | ✓ | ✓ |
| `0x3F` | Green/Blue Wave |  | ✓ | ✓ | ✓ | ✓ |
| `0x40` | Green/Yellow Wave |  | ✓ | ✓ | ✓ | ✓ |
| `0x41` | Green/Cyan Wave |  | ✓ | ✓ | ✓ | ✓ |
| `0x42` | Green/Purple Wave |  | ✓ | ✓ | ✓ | ✓ |
| `0x43` | Green/White Wave |  | ✓ | ✓ | ✓ | ✓ |
| `0x44` | Blue/Yellow Wave |  | ✓ | ✓ | ✓ | ✓ |
| `0x45` | Blue/Cyan Wave |  | ✓ | ✓ | ✓ | ✓ |
| `0x46` | Blue/Purple Wave |  | ✓ | ✓ | ✓ | ✓ |
| `0x47` | Blue/White Wave |  | ✓ | ✓ | ✓ | ✓ |
| `0x48` | Yellow/Cyan Wave |  | ✓ | ✓ | ✓ | ✓ |
| `0x49` | Yellow/Purple Wave |  | ✓ | ✓ | ✓ | ✓ |
| `0x4A` | Yellow/White Wave |  | ✓ | ✓ | ✓ | ✓ |
| `0x4B` | Cyan/Purple Wave |  | ✓ | ✓ | ✓ | ✓ |
| `0x4C` | Cyan/White Wave |  | ✓ | ✓ | ✓ | ✓ |
| `0x4D` | Purple/White Wave |  | ✓ | ✓ | ✓ | ✓ |
| `0x4E` | Red Stars |  |  |  |  | ✓ |
| `0x4F` | Green Stars |  |  |  |  | ✓ |
| `0x50` | Blue Stars |  |  |  |  | ✓ |
| `0x51` | Yellow Stars |  |  |  |  | ✓ |
| `0x52` | Cyan Stars |  |  |  |  | ✓ |
| `0x53` | Purple Stars |  |  |  |  | ✓ |
| `0x54` | White Stars |  |  |  |  | ✓ |
| `0x55` | Red Background Stars |  |  |  |  | ✓ |
| `0x56` | Green Background Stars |  |  |  |  | ✓ |
| `0x57` | Blue Background Stars |  |  |  |  | ✓ |
| `0x58` | Yellow Background Stars |  |  |  |  | ✓ |
| `0x59` | Cyan Background Stars |  |  |  |  | ✓ |
| `0x5A` | Purple Background Stars |  |  |  |  | ✓ |
| `0x5B` | Red/White Background Stars |  |  |  |  | ✓ |
| `0x5C` | Green/White Background Stars |  |  |  |  | ✓ |
| `0x5D` | Blue/White Background Stars |  |  |  |  | ✓ |
| `0x5E` | Yellow/White Background Stars |  |  |  |  | ✓ |
| `0x5F` | Cyan/White Background Stars |  |  |  |  | ✓ |
| `0x60` | Purple/White Background Stars |  |  |  |  | ✓ |
| `0x61` | White/White Background Stars |  |  |  |  | ✓ |
| `0x62` | Red Breath |  |  |  |  | ✓ |
| `0x63` | Green Breath |  |  |  |  | ✓ |
| `0x64` | Blue Breath |  |  |  |  | ✓ |
| `0x65` | Yellow Breath |  |  |  |  | ✓ |
| `0x66` | Cyan Breath |  |  |  |  | ✓ |
| `0x67` | Purple Breath |  |  |  |  | ✓ |
| `0x68` | White Breath |  |  |  |  | ✓ |
| `0x69` | Red Stacking |  | ✓ | ✓ | ✓ | ✓ |
| `0x6A` | Green Stacking |  | ✓ | ✓ | ✓ | ✓ |
| `0x6B` | Blue Stacking |  | ✓ | ✓ | ✓ | ✓ |
| `0x6C` | Yellow Stacking |  | ✓ | ✓ | ✓ | ✓ |
| `0x6D` | Cyan Stacking |  | ✓ | ✓ | ✓ | ✓ |
| `0x6E` | Purple Stacking |  | ✓ | ✓ | ✓ | ✓ |
| `0x6F` | White Stacking |  | ✓ | ✓ | ✓ | ✓ |
| `0x70` | Full Color Stack |  | ✓ | ✓ | ✓ | ✓ |
| `0x71` | Red to Green Stack |  | ✓ | ✓ | ✓ | ✓ |
| `0x72` | Green to Blue Stack |  | ✓ | ✓ | ✓ | ✓ |
| `0x73` | Blue to Yellow Stack |  | ✓ | ✓ | ✓ | ✓ |
| `0x74` | Yellow to Cyan Stack |  | ✓ | ✓ | ✓ | ✓ |
| `0x75` | Cyan to Purple Stack |  | ✓ | ✓ | ✓ | ✓ |
| `0x76` | Purple to White Stack |  | ✓ | ✓ | ✓ | ✓ |
| `0x77` | Red/Blue/White Snake |  | ✓ | ✓ | ✓ | ✓ |
| `0x78` | Green/Yellow/White Snake |  | ✓ | ✓ | ✓ | ✓ |
| `0x79` | Red/Green/White Snake |  | ✓ | ✓ | ✓ | ✓ |
| `0x7A` | Red/Yellow Snake |  | ✓ | ✓ | ✓ | ✓ |
| `0x7B` | Red/White Snake |  | ✓ | ✓ | ✓ | ✓ |
| `0x7C` | Green/White Snake |  | ✓ | ✓ | ✓ | ✓ |
| `0x7D` | Red Comet Spin |  | ✓ |  |  | ✓ |
| `0x7E` | Green Comet Spin |  | ✓ |  |  | ✓ |
| `0x7F` | Blue Comet Spin |  | ✓ |  |  | ✓ |
| `0x80` | Yellow Comet Spin |  | ✓ |  |  | ✓ |
| `0x81` | Cyan Comet Spin |  | ✓ |  |  | ✓ |
| `0x82` | Purple Comet Spin |  | ✓ |  |  | ✓ |
| `0x83` | White Comet Spin |  | ✓ |  |  | ✓ |
| `0x84` | Red Dot Spin |  | ✓ |  |  | ✓ |
| `0x85` | Green Dot Spin |  | ✓ |  |  | ✓ |
| `0x86` | Blue Dot Spin |  | ✓ |  |  | ✓ |
| `0x87` | Yellow Dot Spin |  | ✓ |  |  | ✓ |
| `0x88` | Cyan Dot Spin |  | ✓ |  |  | ✓ |
| `0x89` | Purple Dot Spin |  | ✓ |  |  | ✓ |
| `0x8A` | White Dot Spin |  | ✓ |  |  | ✓ |
| `0x8B` | Red Segment Spin |  | ✓ |  | ✓ | ✓ |
| `0x8C` | Green Segment Spin |  | ✓ |  | ✓ | ✓ |
| `0x8D` | Blue Segment Spin |  | ✓ |  | ✓ | ✓ |
| `0x8E` | Yellow Segment Spin |  | ✓ |  | ✓ | ✓ |
| `0x8F` | Cyan Segment Spin |  | ✓ |  | ✓ | ✓ |
| `0x90` | Purple Segment Spin |  | ✓ |  | ✓ | ✓ |
| `0x91` | White Segment Spin |  | ✓ |  | ✓ | ✓ |
| `0x92` | Gradient |  |  |  |  | ✓ |

## Dynamic white (`dynamic_white`, mode `0x04`)

| Code | Effect | Color | Length | Direction | Pause | Speed |
|---|---|:-:|:-:|:-:|:-:|:-:|
| `0x01` | White Color Breath | ✓ |  | ✓ |  | ✓ |
| `0x02` | White Color Stars | ✓ |  | ✓ |  | ✓ |
| `0x03` | White Color Meteor | ✓ | ✓ | ✓ |  | ✓ |
| `0x04` | White Color Comet Spin | ✓ | ✓ | ✓ |  | ✓ |
| `0x05` | White Color Dot Spin | ✓ | ✓ | ✓ | ✓ | ✓ |
| `0x06` | White Color Segment Spin | ✓ | ✓ | ✓ | ✓ | ✓ |
| `0x07` | White Color Chasing Dots | ✓ | ✓ | ✓ | ✓ | ✓ |
| `0x08` | White Color Comet | ✓ | ✓ | ✓ | ✓ | ✓ |
| `0x09` | White Color Wave | ✓ | ✓ | ✓ | ✓ | ✓ |
| `0x0A` | White Color Stacking | ✓ | ✓ | ✓ |  | ✓ |

## Music (color) (`music_color`, mode `0x05`)

| Code | Effect | Color | Length | Direction | Pause | Speed |
|---|---|:-:|:-:|:-:|:-:|:-:|
| `0x01` | Sound - Full Color Rhythm Spectrum |  |  |  |  |  |
| `0x02` | Sound - Single Color Rhythm Spectrum | ✓ |  |  |  |  |
| `0x03` | Sound - Full Color Rhythm Stars |  |  |  |  |  |
| `0x04` | Sound - Single Color Rhythm Stars | ✓ |  |  |  |  |
| `0x05` | Sound - Gradient Energy |  | ✓ |  |  |  |
| `0x06` | Sound - Single Color Energy | ✓ | ✓ |  |  |  |
| `0x07` | Sound - Gradient Pulse |  |  |  |  |  |
| `0x08` | Sound - Single Color Pulse | ✓ |  |  |  |  |
| `0x09` | Sound - Full Color Ejection Forward |  | ✓ |  |  |  |
| `0x0A` | Sound - Single Color Ejection Forward | ✓ | ✓ |  |  |  |
| `0x0B` | Sound - Full Color Ejection Backward |  | ✓ |  |  |  |
| `0x0C` | Sound - Single Color Ejection Backward | ✓ | ✓ |  |  |  |
| `0x0D` | Sound - Full Color VuMeter |  | ✓ |  |  |  |
| `0x0E` | Sound - Single Color VuMeter | ✓ | ✓ |  |  |  |
| `0x0F` | Sound - Love & Peace |  |  |  |  |  |
| `0x10` | Sound - Christmas |  |  |  |  |  |
| `0x11` | Sound - Heartbeat |  |  |  |  |  |
| `0x12` | Sound - Party |  |  |  |  |  |

## Music (white) (`music_white`, mode `0x06`)

| Code | Effect | Color | Length | Direction | Pause | Speed |
|---|---|:-:|:-:|:-:|:-:|:-:|
| `0x01` | Sound - White Color Music Blink | ✓ |  |  |  |  |
| `0x02` | Sound - White Color Music Force | ✓ | ✓ |  |  |  |
| `0x03` | Sound - White Color Music Hits | ✓ |  |  |  |  |
| `0x04` | Sound - White Color Music Eject Forward | ✓ |  | ✓ |  |  |
| `0x05` | Sound - White Color Music Eject Backward | ✓ |  | ✓ |  |  |

## Custom (`custom`, mode `0x07`)

| Code | Effect | Color | Length | Direction | Pause | Speed |
|---|---|:-:|:-:|:-:|:-:|:-:|
| `0x01` | Static |  |  |  |  |  |
| `0x02` | Chase Forward |  |  |  |  | ✓ |
| `0x03` | Chase Backward |  |  |  |  | ✓ |
| `0x04` | Chase Middle to Out |  |  |  |  | ✓ |
| `0x05` | Chase Out to Middle |  |  |  |  | ✓ |
| `0x06` | Twinkle |  |  |  |  | ✓ |
| `0x07` | Fade |  |  |  |  | ✓ |
| `0x08` | Comet Forward |  |  |  |  | ✓ |
| `0x09` | Comet Backward |  |  |  |  | ✓ |
| `0x0A` | Comet Middle to Out |  |  |  |  | ✓ |
| `0x0B` | Comet Out to Middle |  |  |  |  | ✓ |
| `0x0C` | Wave Forward |  |  |  |  | ✓ |
| `0x0D` | Wave Backward |  |  |  |  | ✓ |
| `0x0E` | Wave Middle to Out |  |  |  |  | ✓ |
| `0x0F` | Wave Out to Middle |  |  |  |  | ✓ |
| `0x10` | Strobe |  |  |  |  | ✓ |
| `0x11` | Solid Fade |  |  |  |  | ✓ |
| `0x12` | Full Strobe |  |  |  |  | ✓ |
