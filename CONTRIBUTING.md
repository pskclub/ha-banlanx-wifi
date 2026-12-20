# Contributing

Thanks for helping. Here is how to work on the integration.

## Set up

```bash
python3.13 -m venv .venv && . .venv/bin/activate
pip install -r requirements_test.txt
```

## Check your change

```bash
pytest                                   # unit tests and a fake controller
ruff check . && ruff format --check .    # lint and formatting
```

The tests in `tests/` start a fake SP530E on `127.0.0.1`
(`tests/fake_device.py`), so they need no hardware. If you change what the
integration sends or reads, update the fake device to match the real one.

CI also runs [hassfest](https://developers.home-assistant.io/blog/2020/04/16/hassfest/)
and the [HACS action](https://hacs.xyz/docs/publish/action/).

## Effects

Effect tables live in `custom_components/banlanx_wifi/effects.py`. After a
change, regenerate the list:

```bash
python scripts/gen_effects_doc.py
```

## Translations

Edit `custom_components/banlanx_wifi/translations/<language>.json`. Keep
`strings.json` the same as `translations/en.json`. New languages are welcome:
copy `en.json` and translate the values, never the keys.

## Other controllers

Captures from other BanlanX Wi-Fi models help the most. See "Mapping more of
it" in [docs/PROTOCOL.md](docs/PROTOCOL.md). Before you post a capture, remove
the MAC address and leave out chunk 6 (network information).

## Releases

1. Bump `version` in `custom_components/banlanx_wifi/manifest.json` and add a
   `CHANGELOG.md` entry.
2. Publish a GitHub release tagged `vX.Y.Z` with the same version. The release
   workflow checks the tag and attaches `banlanx_wifi.zip`.
