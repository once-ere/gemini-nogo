"""Draw E15 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Scale a, 1 = Rate H, 2 = Derivative, 3 = Classical rate, 4 = Increase.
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


# At k=0 the upward correction is about 11.6102 ppm. At k=8 the size doubles and the
# correction falls to 0.5297 ppm. The negative time derivative indicates that the
# expansion rate is falling.
def expansion():
    start()
    label(117,154,r"\textbf{Expansion rate}")
    label(353,154,r"\textbf{Relative increase in ppm}")
    for left,idx,scale in [(36,1,1.01),(270,4,12)]:
        ticks=[(x/scale,str(x)) for x in ([0,0.5,1] if idx==1 else [0,6,12])]
        axis(left,37,174,96,[(i/4,str(i+1)) for i in range(5)],ticks)
        color="Sea" if idx==1 else "Rust"
        pts=[(left+174*(r[0]-1)/4,37+96*r[idx]/scale) for r in rows]
        line(pts,color+",very thick")
        for x,y in pts[::4]:
            dot(x,y,color,2.2)
    label(130,114,r"$h=LH$","Sea")
    label(382,111,r"$10^6(h/h_0-1)$","Rust")
    label(235,10,r"Scale factor $a$","Slate")
    save("expansion")


if __name__=="__main__":
    expansion()
