"""Draw E16 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Inverse scale, 1 = Clock interval, 2 = Low radiation, 3 = Central case, 4 = High radiation.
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


# At k=0 each visibility is one. At k=32 the central clock interval tends to 0.693146
# and its contrast tends to 0.250001. This row represents the limit at infinite proper
# time.
def visibility():
    start()
    label(168,154,r"\textbf{Visibility as space expands}")
    axis(35,37,268,97,[(i/4,f"{i/4:g}") for i in range(5)],[(0,"0"),(.25,"0.25"),(.5,"0.5"),(.75,"0.75"),(1,"1")])
    for i,color,style in [(2,"Rust","dashed"),(3,"Sea","solid"),(4,"Ink","densely dotted")]:
        pts=[(35+268*(1-r[0]),37+97*r[i]) for r in rows]
        line(pts,color+",very thick,"+style)
        dot(*pts[-1],color)
    label(169,10,r"Expansion coordinate $1-1/a$","Slate")
    label(383,140,r"\textbf{Radiation}","Slate")
    label(383,124,"Late visibility","Slate")
    for y,i,c,r in [(96,4,"Ink","2.56"),(66,3,"Sea","0.64"),(36,2,"Rust","0.16")]:
        label(385,y,fr"$ {r}\quad\to\quad {rows[-1][i]:.4f}$",c)
    save("visibility")


if __name__=="__main__":
    visibility()
