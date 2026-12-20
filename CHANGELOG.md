# Changelog

All notable changes to this project. Versions follow
[Semantic Versioning](https://semver.org/).

## 0.3.0 (first public release)

- Entity names and select options are translated (English and Thai). Mode,
  Audio input and Power-on state options are now language-independent keys
  such as `music_color`, `line_in` and `restore`.
- Setup suggests the network Home Assistant is on, checks the network you type,
  and refuses networks bigger than a /22.
- New: diagnostics download, with the IP and MAC address hidden.
- State refreshes straight after every command, even when commands come
  quickly one after another.
- Fixed the effect name "Rainbow Metor" → "Rainbow Meteor".
- Tests against a fake controller, hassfest and HACS checks in CI.
- Documentation: README (English and Thai), protocol notes and the full effect
  list.

## 0.2.0

- Private version: light, mode, effect, speed, length, direction, auto-cycle,
  play, audio input, sensitivity and power-on state; unicast discovery and IP
  recovery by MAC.
