"""Draw E18 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Coupling, 1 = Strength, 2 = Plus chance, 3 = Selected Z, 4 = Average X.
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


# At k=16 a plus reading has probability 0.71213 and leaves mean Z about 0.91774. At
# k=32 the readout is sharp. The unconditional X component vanishes. Divide X by 0.8
# for the retained contrast fraction.
def instrument():
    start()
    label(167,153,r"\textbf{Information and disturbance}")
    axis(34,37,265,96,[(0,"0"),(.5,"0.125"),(1,"0.25")],[(0,"0"),(.5,"0.5"),(1,"1")])
    for idx,c in [(1,"Sea,very thick"),(4,"Rust,thick,dashed")]:
        line([(34+1060*r[0],37+96*r[idx]/(.8 if idx==4 else 1)) for r in rows],c)
    dot(166.5,37+96/2**.5,"Ink")
    label(166,10,"Pointer coupling","Slate")
    label(382,128,r"\textbf{Readout strength}","Sea")
    label(382,110,"Solid line")
    label(382,78,r"\textbf{Retained contrast}","Rust")
    label(382,60,"Dashed line")
    label(382,27,"Equal at midpoint","Slate")
    save("instrument")


if __name__=="__main__":
    instrument()
