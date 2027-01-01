"""Use the shared Markdown subset and TeX layout, with separate title and output files."""
import argparse
from pathlib import Path
import sys

base=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(base/"tools"))
import edition as ed

args=argparse.ArgumentParser()
args.add_argument("--check",action="store_true")
args.add_argument("--pdf",action="store_true")
args.add_argument("--figures",action="store_true")
args.add_argument("--book", choices=["mach-technical","mach-guide"])
opts=args.parse_args()
if opts.check and (opts.pdf or opts.figures):
    args.error("Use --check by itself")
# Point the shared typesetter at this edition. Use separate build directories to avoid collisions between figures.
ed.DOC=base/"docs/mach"
ed.TMP=base/"build/mach-tex"
# Apply the running header and edition colors while retaining the shared typography.
ed.PRE=ed.PRE.replace("SPACETIME\\quad /\\quad FIVE NO-GO THEOREMS","DUST AND GRAVITY\\quad /\\quad 3 + 1").replace("006860","115E70").replace("A03D22","AD411D")
ed.ED={"mach-technical":ed.ED["technical"],"mach-guide":ed.ED["guide"]}
if not opts.check:
    ed.TMP.mkdir(parents=True,exist_ok=True)
    ed.OUT.mkdir(parents=True,exist_ok=True)
ed.FIGURE_SOURCES=ed.example_art(6, 10, opts.figures)
ed.FIGURE_SOURCES.update(ed.example_art(24, 25, opts.figures))
for name in ([opts.book] if opts.book else ed.ED):
    ed.build(name,opts)
