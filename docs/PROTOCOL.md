# BanlanX Wi-Fi protocol (SP530E)

Notes for contributors. This is what the integration speaks, as worked out by
watching the controller and diffing its status after each command. It was
mapped on an **SP530E, firmware V2.0.13, model code `0x4E`**. Other BanlanX
Wi-Fi controllers seem to share the transport (the FT001 and SP531E do), but
their status layout and effect tables may differ.

The controller has two services on the LAN:

| Service | Transport | Port | Used for |
|---|---|---|---|
| SPNET | UDP | 6454 | Discovery, and waking the control port |
| SPTECH | TCP | 8587 | Status and commands |

There is no authentication and no encryption. Anyone on the same network can
control the strip, the same as with the vendor app.

## Discovery (SPNET, UDP 6454)

Send this 14-byte probe to the controller's address (unicast works; so does
broadcast, when your network lets it through):

```
53 70 4e 65 74 00 00 20 00 00 00 00 02 e0      "SpNet\0\0" 0x20 ...
```

A controller answers from port 6454 with a 14-byte reply prefix followed by a
body:

```
53 70 4e 65 74 00 00 21 00 00 00 00 00 01      reply prefix ("SpNet\0\0" 0x21 ...)
```

| Body offset | Size | Meaning |
|---|---|---|
| 3 | 1 | Model code (`0x4E` for the SP530E) |
| 5 | 6 | MAC address |
| 11 | 1 | Name length *n* |
| 12 | *n* | Name set in the BanlanX app (UTF-8) |

Other bytes are not decoded yet.

**Important:** the TCP control port stays closed until the controller has
seen a probe recently. The integration sends a probe before every TCP session
(`BanlanxClient._wake`).

## Control (SPTECH, TCP 8587)

Every message, in both directions, is a 13-byte header and a payload:

```
53 50 54 45 43 48 00   cmd   00 00 00   len_hi len_lo   payload...
"SPTECH\0"             1 B   3 B zero   2 B big endian
```

The controller takes one client at a time, so the integration opens a short
connection per command and never two at once. Only the status query answers.
Write commands are fire-and-forget: the integration sends them, waits a moment,
and reads the status again to confirm.

### Commands

Payloads match the BLE protocol of BanlanX's SP6xx family (UniLED's
`banlanx_6xx`).

| Cmd | Name | Payload | Notes |
|---|---|---|---|
| `0x02` | Status | *(empty)* | Answers with a status payload (below). |
| `0x0B` | Power-on state | `state` | `0` off, `1` on, `2` restore previous state. |
| `0x50` | Power | `on` | `0` off, `1` on. |
| `0x51` | Brightness | `channel level` | `channel` `0` = colour level, `1` = white level; `level` 0 to 255. |
| `0x52` | Static colour | `r g b level` | Also switches to the static colour mode. |
| `0x53` | Mode and effect | `mode effect` | Codes in [EFFECTS.md](EFFECTS.md). |
| `0x54` | Speed | `speed` | 1 to 10. |
| `0x55` | Length | `length` | 1 to 150. |
| `0x56` | Direction | `dir` | `1` forward, `0` reverse. |
| `0x57` | Effect colour | `r g b` | Tint for effects that take a colour. |
| `0x58` | Auto-cycle | `on` | Cycle through the effects of the current mode. |
| `0x59` | Audio input | `input` | `0` built-in mic, `1` music player (line in), `2` external mic. |
| `0x5A` | Sensitivity | `level` | 1 to 16, for music modes. |
| `0x5D` | Play / pause | `on` | Pauses effects that support it. |

### Modes

| Code | Mode |
|---|---|
| `0x01` | Static colour |
| `0x02` | Static white |
| `0x03` | Dynamic colour |
| `0x04` | Dynamic white |
| `0x05` | Music, colour |
| `0x06` | Music, white |
| `0x07` | Custom |

White modes (`0x02`, `0x04`, `0x06`) only exist on strips with a white channel.

### Status payload

The first byte is *n*. Then come chunks, each `type (1 byte) | size (n + 1
bytes, big endian) | data`. On the SP530E *n* is 1, so sizes are 2 bytes.

| Chunk type | Content |
|---|---|
| 1 | Firmware: `[2..9]` version string such as `V2.0.13`, `[16]` power-on state |
| 3 | Channel state (below) |
| 6 | Network information (not decoded; it may contain your Wi-Fi details, so never paste it in an issue) |

Channel chunk (type 3):

| Offset | Meaning |
|---|---|
| 1 | Light type: `0x86` SPI RGB, `0x8E` SPI RGBCCT (`type & 0x7F == 0x06` means no white channel) |
| 3 | Power |
| 4 | Auto-cycle |
| 6 | Mode |
| 7 | Effect |
| 8 | Play (not paused) |
| 9 | Colour level |
| 10 | White level |
| 11 to 13 | Static RGB |
| 16 | Speed |
| 17 | Length |
| 18 | Direction (`1` forward) |
| 19 | Sensitivity |
| 20 | Audio input |
| 21 to 23 | Effect RGB |

## Mapping more of it

To decode a new field or a new model:

1. Read the status (`BanlanxClient("<ip>").async_status()` or a raw `0x02`
   query) and save the channel chunk.
2. Change one setting in the BanlanX app.
3. Read the status again and diff the two chunks.

When you share captures in an issue, remove the MAC address and leave out
chunk 6.
