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
args.add_argument("--book", choices=["clock-technical","clock-guide"])
opts=args.parse_args()
if opts.check and (opts.pdf or opts.figures):
    args.error("Use --check by itself")
# Point the shared typesetter at this edition. Use separate build directories to avoid collisions between figures.
ed.DOC=base/"docs/clock"
ed.ROOT=base/"build/clock-layout"
import subprocess
import shutil
art=ed.ROOT/"tools"
art.mkdir(parents=True,exist_ok=True)
for case in sorted((base/"examples").glob("[0-9][0-9]-*")):
    if not 11 <= int(case.name[:2]) <= 16:
        continue
    # Regenerate vector artwork from the checked tables only when requested.
    if opts.figures:
        subprocess.run([sys.executable,case/"code/python/plot.py"],check=True)
    for drawing in (case/"figures").glob("*.tikz"):
        shutil.copyfile(drawing,art/drawing.name)
ed.TMP=base/"build/clock-tex"
# Apply the running header and edition colors while retaining the shared typography.
ed.PRE=ed.PRE.replace("SPACETIME\\quad /\\quad FIVE NO-GO THEOREMS","QUANTUM MATTER AND GRAVITY\\quad /\\quad 3 + 1").replace("006860","244D97").replace("A03D22","AD411A")
ed.PRE=ed.PRE.replace("E7F4F1","E8F0FC")
ed.ED={"clock-technical":ed.ED["technical"],"clock-guide":ed.ED["guide"]}
if not opts.check:
    ed.TMP.mkdir(parents=True,exist_ok=True)
    ed.OUT.mkdir(parents=True,exist_ok=True)
for name in ([opts.book] if opts.book else ed.ED):
    ed.build(name,opts)
