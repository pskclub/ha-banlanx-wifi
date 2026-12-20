"""Write docs/EFFECTS.md from the effect tables.

Run from the repository root after changing effects.py:

    python scripts/gen_effects_doc.py
"""

from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from custom_components.banlanx_wifi.effects import EFFECTS, INFERRED_NAMES, MODE_KEYS  # noqa: E402

TRANSLATIONS = ROOT / "custom_components/banlanx_wifi/translations/en.json"
TARGET = ROOT / "docs/EFFECTS.md"

HEADER = """\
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

Total: {total} effects.
"""


def render() -> str:
    labels = json.loads(TRANSLATIONS.read_text())["entity"]["select"]["mode"]["state"]
    total = sum(len(t) for t in EFFECTS.values())
    lines = [HEADER.format(total=total)]
    tick = {True: "✓", False: ""}
    for mode, table in EFFECTS.items():
        key = MODE_KEYS[mode]
        lines += [
            f"## {labels[key]} (`{key}`, mode `0x{mode:02X}`)",
            "",
            "| Code | Effect | Color | Length | Direction | Pause | Speed |",
            "|---|---|:-:|:-:|:-:|:-:|:-:|",
        ]
        for code, fx in table.items():
            name = fx.name + (" *(inferred)*" if (mode, code) in INFERRED_NAMES else "")
            flags = (fx.colorable, fx.sizeable, fx.directional, fx.pausable, fx.speedable)
            lines.append(f"| `0x{code:02X}` | {name} | " + " | ".join(tick[f] for f in flags) + " |")
        lines.append("")
    return "\n".join(lines)


if __name__ == "__main__":
    TARGET.write_text(render())
    print(f"wrote {TARGET.relative_to(ROOT)}")
