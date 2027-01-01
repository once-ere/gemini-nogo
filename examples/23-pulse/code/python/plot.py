"""Draw E23 using its recorded Python values. All coordinates are TeX points."""
import csv
from math import log10
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Width T, 1 = Amplitude, 2 = Noise d, 3 = Error chance, 4 = Energy.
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


# At k=6 the wrong-label chance is about 2.96 percent. At k=30 it is about 0.00607
# percent, or 61 per million. This assumes perfect calibration and an ideal Gaussian
# with infinite tails.
def pulse():
    start()
    label(167,154,r"\textbf{A slower measurement}")
    axis(46,37,253,98,[(j/4,str(2*j)) for j in range(5)],
         [((j+5)/6,r"$10^{"+str(j)+"}$") for j in (-5,-3,-1,1)])
    for idx,col,c in [(4,"Rust","dashed"),(3,"Sea","solid")]:
        pts=[(46+253*r[0]/8,37+98*(log10(r[idx])+5)/6) for r in rows]
        line(pts,col+",very thick,"+c)
        for a,b in pts[::5]:
            dot(a,b,col,1.8)
    label(170,10,"Pulse width","Slate")
    label(383,127,r"\textbf{Readout error}","Sea")
    label(383,107,"Solid line")
    label(383,76,r"\textbf{Radiated energy}","Rust")
    label(383,56,"Dashed line")
    label(383,25,"Logarithmic axis","Slate")
    save("pulse")


if __name__=="__main__":
    pulse()
