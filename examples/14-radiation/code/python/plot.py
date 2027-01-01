"""Draw E14 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Momentum, 1 = Warmer, 2 = Cooler, 3 = Radiation, 4 = Coherence.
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
\definecolor{Sea}{HTML}{244D97}
\definecolor{Rust}{HTML}{AD411A}
\definecolor{Pale}{HTML}{E7F4F1}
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


# At k=0 both occupations equal one half but the radiation weight vanishes. At k=4 the
# momentum is one and the coherence is 0.037435. The sampled range ends at 12. The
# full radiation integral also includes its tail.
def radiation():
    start()
    label(120,154,r"\textbf{Occupation per mode}")
    label(350,154,r"\textbf{Radiation per momentum step}")
    xticks=[(i/3,str(4*i)) for i in range(4)]
    axis(36,37,174,96,xticks,[(0,"0"),(.5,"0.25"),(1,"0.5")])
    axis(274,37,174,96,xticks,[(0,"0"),(.5,"0.08"),(1,"0.16")])
    for i,c in [(1,"Sea,very thick"),(2,"Rust,very thick,dashed")]:
        line([(36+174*r[0]/12,37+192*r[i]) for r in rows],c)
    label(161,113,"Warmer","Sea")
    label(161,94,"Cooler","Rust")
    pts=[(274+174*r[0]/12,37+600*r[3]) for r in rows]
    canvas.append(r"\fill[Sea!12] "+" -- ".join(f"({x:.4f},{y:.4f})" for x,y in pts+[(448,37)])+" -- cycle;")
    line(pts,"Sea,very thick")
    label(394,113,r"Area $=0.64$","Slate")
    label(394,96,"with tail","Slate")
    label(235,10,r"Dimensionless comoving momentum $x$","Slate")
    save("radiation")


if __name__=="__main__":
    radiation()
