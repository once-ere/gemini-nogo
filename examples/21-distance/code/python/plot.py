"""Draw E21 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Separation, 1 = Correlation, 2 = Matching, 3 = Opposite, 4 = Small eigenvalue.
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


# At k=0 the opposite pair keeps all contrast. At k=8 the devices are half a
# wavelength apart and the correlation is negative. Matching changes now keep more
# contrast. A tiny negative eigenvalue at zero distance is roundoff.
def distance():
    start()
    label(116,153,r"\textbf{Field correlation}")
    label(351,153,r"\textbf{Pair visibility}")
    ticks=[(0,"0"),(.25,r"$\pi$"),(.5,r"$2\pi$"),(.75,r"$3\pi$"),(1,r"$4\pi$")]
    axis(38,37,174,96,ticks,[(0,"$-0.6$"),(3/8,"0"),(1,"1")])
    axis(269,37,174,96,ticks,[(0,"0"),(.25,"0.25"),(1,"1")])
    line([(38+174*j/32,73+60*r[1]) for j,r in enumerate(rows)],"Ink,thick")
    for idx,c in [(2,"Sea,very thick"),(3,"Rust,thick,dashed")]:
        line([(269+174*j/32,37+96*r[idx]) for j,r in enumerate(rows)],c)
    label(391,119,"Opposite","Rust")
    label(391,101,"Matching","Sea")
    label(235,10,r"Separation in phase units $x=\omega d$","Slate")
    save("distance")


if __name__=="__main__":
    distance()
