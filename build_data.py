#!/usr/bin/env python3
"""Vezme data/rhymes.json (nebo data/sample.json) a zapíše docs/data.js."""
import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
src = root / "data" / "rhymes.json"
if not src.exists():
    src = root / "data" / "sample.json"
    print("data/rhymes.json neexistuje, používám sample.json", file=sys.stderr)

data = json.loads(src.read_text(encoding="utf-8"))
rhymes = data["rhymes"] if isinstance(data, dict) else data

out = root / "docs" / "data.js"
out.parent.mkdir(exist_ok=True)
out.write_text(
    "window.RHYMES = " + json.dumps(rhymes, ensure_ascii=False, indent=1) + ";\n",
    encoding="utf-8",
)
print(f"{src.name}: {len(rhymes)} říkadel -> {out}")
