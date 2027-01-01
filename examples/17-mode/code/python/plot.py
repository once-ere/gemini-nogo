"""Draw E17 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Time, 1 = Occupation, 2 = Interaction, 3 = Overlap, 4 = Signal.
with (HERE/"results/python.csv").open() as stream:
    rows = [list(map(float,fields[2:])) for fields in csv.reader(stream)]
canvas = []


# Start a new drawing in printer points, with a fixed canvas shared by all examples.
def start():
    canvas.clear()
    canvas.append(r"""\begin{tikzpicture}[x=1pt,y=1pt,font=\sffamily\small]
\fill[Mist,rounded corners=5pt] (0,0) rectangle (470,170);""")


def label(x,y,t,c="Ink",anchor="center"):
    canvas.append(fr"\node[{c},anchor={anchor}] at ({x},{y}) {{{t}}};")


def line(points,style="Rule"):
    pts = " -- ".join(f"({x:.3f},{y:.3f})" for x,y in points)
    canvas.append(fr"\draw[{style}] {pts};")


def dot(x,y,c="Sea",r=2.7):
    canvas.append(fr"\fill[{c}] ({x:.3f},{y:.3f}) circle ({r}pt);")


# Keep drawing coordinates in the example so both books can embed the same vector art.
def save(name):
    folder=HERE/"figures"
    folder.mkdir(exist_ok=True)
    (folder/(name+".tikz")).write_text("\n".join(canvas+["\\end{tikzpicture}",""]),encoding="utf8")
    (folder/"draw.tex").write_text(r"""\documentclass[11pt]{article}
\usepackage[T1]{fontenc}
\usepackage{lmodern,amsmath,amssymb,tikz}
\definecolor{Ink}{HTML}{162F43}
\definecolor{Sea}{HTML}{604197}
\definecolor{Rust}{HTML}{00705F}
\definecolor{Pale}{HTML}{EEEAF9}
\definecolor{Mist}{HTML}{EBF1F6}
\definecolor{Rule}{HTML}{B5C9D0}
\definecolor{Slate}{HTML}{435F72}
\setlength{\textwidth}{476pt}
\setlength{\oddsidemargin}{-3pt}
\pagestyle{empty}
\begin{document}
\centering
\input{NAME.tikz}
\end{document}
""".replace("NAME",name),encoding="utf8")


# Each tick is a pair of a normalized position and a printed label. TikZ measures y upward.
def axis(x,y,w,h,xticks,yticks):
    for ratio,txt in yticks:
        Y=y+ratio*h
        line([(x,Y),(x+w,Y)])
        label(x-3,Y,txt,"Slate","east")
    for ratio,txt in xticks:
        X=x+w*ratio
        label(X,y-12,txt,"Slate")
    line([(x,y+h),(x,y),(x+w,y)],"Slate")


# At k=16 the mode carries 0.5 energy units and the interaction carries -0.5. At k=32
# the field returns to vacuum while the pointer signal reaches one. A near-zero
# occupation at that row is expected.
def mode():
    start()
    label(117,153,r"\textbf{One orbit of the field}")
    # The positive branch displacement has a radius of 1/2.
    line([(42,88),(197,88)],"Slate,->")
    line([(170,26),(170,147)],"Rule")
    arc=[(170-200*r[1],88-100*r[1]**.5*(max(0,2-4*r[1]))**.5*(1 if i<=16 else -1)) for i,r in enumerate(rows)]
    line(arc,"Sea,very thick")
    dot(*arc[0],"Rust",3)
    label(189,74,"0","Slate")
    label(55,74,"$-1$","Slate")
    line(arc[6:9],"Sea,very thick,->")
    label(116,11,"Complex displacement","Slate")
    label(345,153,r"\textbf{What remains?}")
    axis(260,37,182,96,[(0,"0"),(.5,r"$\pi$"),(1,r"$2\pi$")],[(0,"0"),(.5,"0.5"),(1,"1")])
    for idx,c in [(1,"Sea,thick,dashed"),(4,"Rust,very thick")]:
        line([(260+182*i/32,37+96*r[idx]) for i,r in enumerate(rows)],c)
    label(351,10,"Time in radians","Slate")
    save("mode")


if __name__=="__main__":
    mode()
