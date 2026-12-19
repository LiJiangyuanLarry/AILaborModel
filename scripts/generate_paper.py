"""Build the manuscript's generated inputs from a fresh checkout."""

import os
from pathlib import Path

if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    # The figures use only Matplotlib's bundled fonts. Avoid a system-wide font scan.
    os.environ.setdefault("MPLCONFIGDIR", str(root / ".cache" / "matplotlib"))
    os.environ.setdefault("MPL_IGNORE_SYSTEM_FONTS", "1")
    from ai_labor.paper.build import build

    build(root / "paper")
