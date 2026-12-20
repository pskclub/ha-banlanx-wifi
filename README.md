# BanlanX Wi-Fi LED for Home Assistant

[![HACS Custom](https://img.shields.io/badge/HACS-Custom-41BDF5.svg)](https://hacs.xyz/docs/faq/custom_repositories)
[![Validate](https://github.com/pskclub/ha-banlanx-wifi/actions/workflows/validate.yml/badge.svg)](https://github.com/pskclub/ha-banlanx-wifi/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Control **BanlanX SP530E** Wi-Fi LED strip controllers from Home Assistant over
your local network. No cloud account, no Bluetooth, no vendor app running in
the background.

[ภาษาไทย](README.th.md)

[![Open your Home Assistant instance and open this repository in HACS.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=pskclub&repository=ha-banlanx-wifi&category=integration)

## Contents

- [Features](#features)
- [Supported hardware](#supported-hardware)
- [Installation](#installation)
- [Adding a controller](#adding-a-controller)
- [Entities](#entities)
- [Examples](#examples)
- [How it works](#how-it-works)
- [Troubleshooting](#troubleshooting)
- [Limitations](#limitations)
- [Contributing](#contributing)
- [Credits](#credits)

## Features

- **Local only.** Talks to the controller on your LAN (UDP 6454 and TCP 8587).
- **Setup from the UI.** Type an IP address, or let it scan your network.
- **Full light entity.** On and off, brightness, RGB colour, white (on strips
  with a white channel) and **199 built-in effects**, all from the standard
  light card and `light.turn_on`.
- **Every setting the app has.** Mode, effect, speed, length, direction,
  auto-cycle, play and pause, music mode audio input and microphone
  sensitivity, and the power-on state.
- **Smart availability.** Controls that the current effect ignores (for
  example *Effect speed* on a static colour) show as unavailable, so a
  dashboard only offers what does something.
- **Follows the controller.** If your router gives the controller a new IP
  address, the integration finds it again by its MAC address.
- **Works behind Docker NAT.** Discovery uses unicast, so it works even where
  broadcasts can't reach your LAN, such as Docker Desktop on macOS or Windows.
- **English and Thai** entity names, plus a diagnostics download for bug
  reports.

## Supported hardware

| Controller | Firmware | Status |
|---|---|---|
| BanlanX **SP530E** (model code `0x4E`) | V2.0.13 | Tested |
| Other BanlanX Wi-Fi controllers (SP53xE family) | | Untested. They may work if they speak the same protocol. Please [report what happens](https://github.com/pskclub/ha-banlanx-wifi/issues/new?template=device_report.yml). |

Bluetooth-only BanlanX controllers are not supported; use
[UniLED](https://github.com/monty68/uniled) for those. For the **FT001**
aquarium controller see [banlanx-ft001](https://github.com/sxzcy/banlanx-ft001).

## Installation

You need Home Assistant **2024.11 or newer**.

### HACS (recommended)

1. Click the **Open in HACS** button above, or in HACS open the menu
   (⋮) → **Custom repositories**, add `https://github.com/pskclub/ha-banlanx-wifi`
   with type **Integration**.
2. Search HACS for **BanlanX Wi-Fi LED** and download it.
3. Restart Home Assistant.

### Manual

1. Download `banlanx_wifi.zip` from the
   [latest release](https://github.com/pskclub/ha-banlanx-wifi/releases/latest).
2. Unzip it into `config/custom_components/banlanx_wifi/` (create the folders
   if they don't exist), so that `manifest.json` ends up at
   `config/custom_components/banlanx_wifi/manifest.json`.
3. Restart Home Assistant.

## Adding a controller

First set the controller up on your Wi-Fi with the BanlanX app, as the
manufacturer describes. Then, in Home Assistant:

1. Go to **Settings → Devices & services → Add integration** and pick
   **BanlanX Wi-Fi LED (SP530E)**.
2. Either:
   - type the controller's **IP address**, or
   - leave it empty and check **Network to scan**. It suggests the network
     Home Assistant is on; change it if your controllers live elsewhere. It
     takes a network up to a /22 (1022 addresses), such as `192.168.1.0/24`.
3. Pick the controller from the list. Its name is the one you gave it in the
   BanlanX app.

Repeat for each controller. Each one becomes a device with its own entities.

> **Docker Desktop (macOS, Windows):** the suggested network can be Docker's
> internal one. Change it to your home network, for example `192.168.1.0/24`.

> **Tip:** give each controller a fixed address (a DHCP reservation in your
> router). The integration does find a controller that moved, but only after
> two missed polls and only within the same /24.

## Entities

Names below are in English; they follow your Home Assistant language (English
and Thai are included).

| Entity | Type | What it does | Available |
|---|---|---|---|
| *(device name)* | `light` | On and off, brightness, RGB colour, white, effects. The `mode` attribute shows the current mode. | Always |
| Mode | `select` | Static colour, static white, dynamic colour, dynamic white, music (colour), music (white), custom. | Always |
| Effect | `select` | The effects of the current mode. The same list as the light's effect picker. | Always |
| Effect speed | `number` | 1 to 10 | When the effect has a speed |
| Effect length | `number` | 1 to 150 | When the effect has a length |
| Reverse direction | `switch` | Runs the effect the other way. | When the effect has a direction |
| Auto-cycle effects | `switch` | Cycles through the effects of the current mode. | Dynamic modes |
| Play effect | `switch` | Off pauses the effect. | When the effect can pause |
| Microphone sensitivity | `number` | 1 to 16 | Music modes |
| Audio input | `select` | Built-in microphone, music player (line in), external microphone. *(Configuration)* | Music modes |
| Power-on state | `select` | Off, on, or previous state after a power cut. *(Configuration)* | Always |

White modes only appear on strips that have a white channel.

### How the light entity maps to the controller

| You call `light.turn_on` with | The controller gets |
|---|---|
| `rgb_color` | Static colour mode with that colour |
| `effect` | That effect. If it belongs to another mode, the mode changes too. |
| `effect` and `rgb_color` | The effect, tinted with the colour (effects that take a colour) |
| `white` | Static white mode at that level |
| `brightness` | The colour level, or the white level in a white mode |

The full effect list, with the controls each effect uses, is in
[docs/EFFECTS.md](docs/EFFECTS.md).

## Examples

Entity IDs below assume a controller named *Desk* added while Home Assistant was
in English. Check the real IDs on your device page.

Warm movie lighting:

```yaml
action: light.turn_on
target:
  entity_id: light.desk
data:
  rgb_color: [255, 120, 30]
  brightness: 90
```

A slow rainbow:

```yaml
- action: light.turn_on
  target:
    entity_id: light.desk
  data:
    effect: Rainbow Wave
- action: number.set_value
  target:
    entity_id: number.desk_effect_speed
  data:
    value: 3
```

Make the strip react to music from its microphone:

```yaml
- action: select.select_option
  target:
    entity_id: select.desk_mode
  data:
    option: music_color
- action: select.select_option
  target:
    entity_id: select.desk_effect
  data:
    option: "Sound - Full Color Rhythm Spectrum"
```

Select options for **Mode**, **Audio input** and **Power-on state** are
language-independent keys:

| Entity | Options |
|---|---|
| Mode | `static_color`, `static_white`, `dynamic_color`, `dynamic_white`, `music_color`, `music_white`, `custom` |
| Audio input | `internal_mic`, `line_in`, `external_mic` |
| Power-on state | `off`, `on`, `restore` |

Effect options are the effect names in [docs/EFFECTS.md](docs/EFFECTS.md).

## How it works

- Home Assistant asks each controller for its status every **15 seconds**, and
  again right after every command.
- Commands go out over a short TCP connection. The controller doesn't confirm
  them, so the integration reads the status back to show what really
  happened.
- Changes made in the BanlanX app or with the remote show up at the next poll.
- The protocol is documented in [docs/PROTOCOL.md](docs/PROTOCOL.md).

## Troubleshooting

**"No new BanlanX controller answered"**

- The controller must be powered and on the same network (and VLAN) as Home
  Assistant. Check that it works in the BanlanX app.
- A firewall between them must allow UDP port 6454 and TCP port 8587.
- If you typed an address, try a network scan instead, or the other way
  round.
- Already-added controllers are not listed again.

**The device is unavailable, or commands sometimes fail**

- The controller handles one connection at a time. Close the BanlanX app on
  your phone while Home Assistant is controlling the strip.
- Give the controller a fixed IP address (DHCP reservation).
- Weak Wi-Fi at the controller shows up as timeouts in the log.

**Debug logs**

Add this to `configuration.yaml`, restart, and reproduce the problem:

```yaml
logger:
  default: warning
  logs:
    custom_components.banlanx_wifi: debug
```

**Reporting a bug**

Open the device page → ⋮ → **Download diagnostics** and attach the file to
your [issue](https://github.com/pskclub/ha-banlanx-wifi/issues). The download
hides the controller's IP and MAC address.

## Limitations

- Only the SP530E on firmware V2.0.13 has been tested.
- Strip setup (LED chip type, colour order, number of LEDs, segments) and
  custom mode patterns are set in the BanlanX app. Home Assistant can pick
  custom mode effects but not edit them.
- Status is polled, so changes made outside Home Assistant can take up to 15
  seconds to show.
- Effect names come from the vendor's Bluetooth tables; five are inferred
  (see [docs/EFFECTS.md](docs/EFFECTS.md)).
- Like the vendor app, the local protocol has no password. Anything on your
  network can control the controller.

## Contributing

Bug reports, captures from other models and pull requests are welcome.

```bash
python3.13 -m venv .venv && . .venv/bin/activate
pip install -r requirements_test.txt
pytest            # tests run against a fake controller on localhost
ruff check . && ruff format --check .
```

- The protocol is in [docs/PROTOCOL.md](docs/PROTOCOL.md). It also explains how
  to map new fields by diffing status captures.
- After changing `effects.py`, run `python scripts/gen_effects_doc.py` to
  update [docs/EFFECTS.md](docs/EFFECTS.md). A test checks it.
- More in [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits

- Effect tables and command payloads follow
  [UniLED](https://github.com/monty68/uniled) by Phil M (MIT), which controls
  BanlanX controllers over Bluetooth.
- [banlanx-ft001](https://github.com/sxzcy/banlanx-ft001) showed that BanlanX
  Wi-Fi controllers use the SPTECH and SPNET protocols.
- The SP530E's Wi-Fi status layout was mapped for this integration.

This project is not affiliated with or endorsed by BanlanX. "BanlanX" is a
trademark of its owner and is used here only to say which devices this works
with.

## License

[MIT](LICENSE). Third-party notices are in [NOTICE](NOTICE).
