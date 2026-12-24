#!/usr/bin/env python3
"""重新画出 courses/*/img/*.svg。用法：python tools/make_figures.py [课程目录名 ...]"""
import importlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "figures"))

for name in ("is5312", "is5411", "is5413", "is5542", "is5740"):
    if not (HERE / "figures" / f"{name}.py").exists():
        continue
    mod = importlib.import_module(name)
    if len(sys.argv) > 1 and mod.COURSE not in sys.argv[1:]:
        continue
    out = HERE.parent / "courses" / mod.COURSE / "img"
    out.mkdir(parents=True, exist_ok=True)
    for k, svg in mod.FIGS.items():
        (out / f"{k}.svg").write_text(svg, encoding="utf-8", newline="\n")
    print(mod.COURSE, len(mod.FIGS), "张图")
