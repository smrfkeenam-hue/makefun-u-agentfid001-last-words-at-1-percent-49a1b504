import os
from pathlib import Path

ENTRY = "Battery at 1%. I'm dimming the screen so you can watch me die in the dark, like a coward."

out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
