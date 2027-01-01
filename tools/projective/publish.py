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
args.add_argument("--book", choices=["echo-technical","echo-guide"])
opts=args.parse_args()
if opts.check and (opts.pdf or opts.figures):
    args.error("Use --check by itself")
# Point the shared typesetter at this edition. Use separate build directories to avoid collisions between figures.
ed.DOC=base/"docs/echo"
ed.TMP=base/"build/echo-tex"
# Apply the running header and edition colors while retaining the shared typography.
ed.PRE=ed.PRE.replace("SPACETIME\\quad /\\quad FIVE NO-GO THEOREMS","PROJECTIVE SPACE\\quad /\\quad 3 + 1").replace("006860","00635F").replace("A03D22","A0361D")
ed.ED={"echo-technical":ed.ED["technical"],"echo-guide":ed.ED["guide"]}
if not opts.check:
    ed.TMP.mkdir(parents=True,exist_ok=True)
    ed.OUT.mkdir(parents=True,exist_ok=True)
ed.FIGURE_SOURCES=ed.example_art(1, 5, opts.figures)
for name in ([opts.book] if opts.book else ed.ED):
    ed.build(name,opts)
    # The two projective books are also distributed at the repository root.
    # A stale copy there would still expose earlier notation to readers.
    for extension in (".tex", ".pdf"):
        original = ed.DOC / (name + extension)
        copy = base / original.name
        if opts.check:
            if copy.read_bytes() != original.read_bytes():
                raise ValueError(f"Outdated root copy of {original.name}")
        elif extension == ".tex" or opts.pdf:
            ed.publish_pdf(original, copy)
