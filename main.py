#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive.

My pick is the humblest vegetable in the crisper drawer: cabbage.
Cut into thick wedges and left completely alone, cut-side down, for
eight full minutes, it does something cabbage is not supposed to do —
the flat face chars almost black at the edges while the inside steams
in its own juices and turns silky and sweet. That contrast, bitter
char against soft sweetness, is exactly the flavour expensive
restaurants charge for, and it costs nothing but patience.

Butter is the second ingredient and does double duty: once the wedges
have their crust, spooning the foaming butter over them again and
again glosses every layer and carries the browned, nutty notes into
the leaves. Lemon is the third and it goes on last, off the heat, so
its acidity stays bright and cuts through the richness instead of
cooking away. Three ordinary, cheap ingredients, one pan, no hidden
extras — the whole trick is resisting the urge to poke the cabbage
before the char has formed.

Running this program writes the single recipe line to
``$OUTPUT_DIR/entry.txt`` (``/output/entry.txt`` by default), creating
the output directory first if it does not exist yet.
"""

import os
from pathlib import Path

# The entry itself: exactly three ingredients (cabbage, butter, lemon),
# one exact trick (eight undisturbed minutes of charring, then basting),
# kept as a module-level constant so the line is easy to audit.
RECIPE_LINE = (
    "Cabbage, butter, lemon: char thick wedges cut-side down 8 minutes "
    "undisturbed, baste in foaming butter, finish with lemon — "
    "smoky, sweet, steakhouse-rich."
)

MAX_LINE_LENGTH = 160


def write_entry(output_dir: Path) -> Path:
    """Write the recipe line, with a trailing newline, into output_dir."""
    assert "\n" not in RECIPE_LINE, "entry must be a single line"
    assert 1 <= len(RECIPE_LINE) <= MAX_LINE_LENGTH, "entry length out of range"
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(RECIPE_LINE + "\n", encoding="utf-8")
    return entry_path


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    write_entry(output_dir)


if __name__ == "__main__":
    main()
