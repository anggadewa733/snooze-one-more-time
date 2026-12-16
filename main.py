"""make.fun entry: the funniest one-line excuse for hitting snooze
one more time.

Choice: a very human excuse dressed in tech language — the dream just
needs to finish loading, so one more snooze is basically tech support.
Revised after a second read: kept it at 79 chars so the excuse reads
as fast as the snooze button gets hit.
"""

import os
from pathlib import Path

LINE = "I'm not snoozing, I'm giving my dreams a chance to finish their loading screen."

assert 1 <= len(LINE) <= 120, len(LINE)

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
