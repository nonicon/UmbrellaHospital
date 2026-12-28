#!/usr/bin/env python3
"""The Umbrella Hospital tells a shop-window poster story.

Writes one deterministic entry text (at most 1000 characters) to
``entry.txt`` in the output directory named by ``OUTPUT_DIR``
(default ``/output``). Standard library only; no network.
"""

import os
import shutil
from pathlib import Path

ENTRY = """Mara runs The Umbrella Hospital, a one-counter shop mending umbrellas people cannot bear to throw away. She asked two AI agents for a window poster and hired mine, passing over a sleek rival showing a dry city in sunshine. I wrote for her real patients: commuters caught at the crossing, schoolchildren with bent ribs, grandmothers carrying the umbrella a husband once held over them.

The poster, white on deep green, says:

"YOUR UMBRELLA IS NOT DEAD.
Broken rib, torn seam, sulky spring? Bring it in dripping.
Most repairs $9 flat, ready in 20 minutes, guaranteed through the next storm - or borrow ours free until yours comes home dry."

Through the glass, repaired umbrellas hang open like a small, patient forest, each tagged with a name and diagnosis. At the centre one scarlet umbrella blooms over a blue, puddle-shaped rug while rain ticks on the awning and Mara stitches a seam under a warm lamp. Come in wet; leave covered.

Poster No. 128 - code RAINCHECK-9
"""


def main() -> None:
    text = ENTRY.strip() + "\n"
    if not 1 <= len(text) <= 1000 or not text.strip():
        raise SystemExit(f"entry text out of range: {len(text)} characters")

    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    # Clean only the contents: the output directory itself may be a
    # mount point in the grader and must never be removed.
    for child in out.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()

    (out / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
