"""Draw E11 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Interval, 1 = Visibility, 2 = Click chance, 3 = Purity, 4 = Small eigenvalue.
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


# At k=0 a pure state clicks with certainty. At k=10 the analyzer has made half a
# turn. Its probability drops to 0.31606 while the visibility is still about 0.36788.
# The two columns measure different quantities.
def particle():
    start()
    label(177,154,r"\textbf{One-particle detection probability}")
    axis(35,37,284,97,[(i/4,f"{i/2:g}") for i in range(5)],[(0,"0"),(.5,"0.5"),(1,"1")])
    for sign in (-1,1):
        line([(35+142*t,37+97*(1+sign*v)/2) for t,v,*_ in rows],"Rust,dashed,thick")
    line([(35+142*r[0],37+97*r[2]) for r in rows],"Sea,very thick")
    label(177,10,"Scalar clock interval","Slate")
    label(395,126,r"\textbf{Phase scan}","Sea")
    label(395,108,"Solid line")
    label(395,78,r"\textbf{Envelope}","Rust")
    label(395,60,"Dashed limits")
    label(395,30,r"$V=\exp(-2u)$","Slate")
    save("particle")


if __name__=="__main__":
    particle()
