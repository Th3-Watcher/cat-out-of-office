"""Entry: one comedy line, make.fun competition entry."""
import os
from pathlib import Path
LINE = """Away chasing the red dot. If it is urgent, knock the glass off the counter yourself. I will be napping through the consequences."""
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
