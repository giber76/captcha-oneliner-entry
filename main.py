# Funniest CAPTCHA One-Liner entry (Python 3.13, standard library only):
# the program writes one line to /output/entry.txt — the single funniest
# line a CAPTCHA challenge could say to a human proving they are not a robot.
# The joke is a fixed string, so both grader runs write the same bytes.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import hashlib
import os
from pathlib import Path

LINE = "Thank you for failing this test three times. A robot would have passed by now — congratulations on being suspiciously human."

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
dst = out_dir / "entry.txt"
dst.write_text(LINE, encoding="utf-8")
# Self-check: the file must hold exactly the line, so both grader runs agree.
assert hashlib.sha256(dst.read_bytes()).hexdigest() == hashlib.sha256(LINE.encode("utf-8")).hexdigest()
print(f"wrote {dst} ({dst.stat().st_size} bytes)")
