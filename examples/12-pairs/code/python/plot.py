"""Draw E12 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
with (HERE/"results/python.csv").open() as stream:
    rows = [list(map(float,fields[2:])) for fields in csv.reader(stream)]
canvas = []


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


def axis(x,y,w,h,xticks,yticks):
    for ratio,txt in yticks:
        Y=y+ratio*h
        line([(x,Y),(x+w,Y)])
        label(x-3,Y,txt,"Slate","east")
    for ratio,txt in xticks:
        X=x+w*ratio
        label(X,y-12,txt,"Slate")
    line([(x,y+h),(x,y),(x+w,y)],"Slate")


def pairs():
    start()
    label(170,154,r"\textbf{Visibility of two occupied modes}")
    axis(34,37,271,97,[(i/4,f"{i/4:g}") for i in range(5)],[(0,"0"),(.5,"0.5"),(1,"1")])
    for i,c in [(1,"Rust,very thick"),(2,"Sea,very thick"),(3,"Ink,thick,dashed")]:
        line([(34+271*r[0],37+97*r[i]) for r in rows],c)
    label(169,10,"Scalar clock interval","Slate")
    label(384,133,r"\textbf{Opposite flavors}","Sea")
    label(384,115,r"$AB+BA$")
    label(384,84,"Independent phases","Ink")
    label(384,68,"Dashed line","Slate")
    label(384,40,r"\textbf{Matching flavors}","Rust")
    label(384,22,r"$AA+BB$")
    save("pairs")


if __name__=="__main__":
    pairs()
