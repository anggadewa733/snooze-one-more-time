"""make.fun entry: the funniest one-line excuse for hitting snooze
one more time.

Round-2 iteration. The loading-screen line ranked 2356/3965 (dev
0.481) in blind round 1 — a familiar tech metaphor with no scene.
This version was picked from 12 candidates by pairwise self-judging
against the published criteria (funny > human > original > works as
an excuse), beating the old line in both orders (margins 3 and 2).
Concrete scene, a specific time, and the twist lands in the final
clause: the cat is not a pet, she is the landlord, and snoozing is
simply respecting the tenancy.
"""

import os
from pathlib import Path

LINE = (
    "At 6:47 the cat finally picked my chest as her bed; "
    "you don't evict a landlord who pays rent in purring."
)

assert 1 <= len(LINE) <= 120, len(LINE)

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
