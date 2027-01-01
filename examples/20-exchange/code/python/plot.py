"""Draw E20 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Time, 1 = Ground chance, 2 = Two-state result, 3 = Field energy, 4 = Interaction.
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


# At k=24 the ground probability is about 0.70022. Multiplying by 1.2 gives 0.84026,
# equal to the last two fields added together. The two-state approximation
# overestimates the transition probability.
def exchange():
    start()
    label(118,153,r"\textbf{Transition probability}")
    label(351,153,r"\textbf{Energy balance}")
    ticks=[(j/3,str(j*2)) for j in range(4)]
    for left,top in [(34,.8),(267,1)]:
        axis(left,37,179,96,ticks,[(0,"0"),(.5,str(top/2)),(1,f"{top:g}")])
    for idx,col in [(2,"Rust,thick,dashed"),(1,"Sea,very thick")]:
        line([(34+179*r[0]/6,37+120*r[idx]) for r in rows],col)
    for i,c in [(3,"Sea,very thick"),(4,"Rust,thick,dashed")]:
        line([(267+179*r[0]/6,37+96*r[i]) for r in rows],c)
    label(86,116,"Simplified","Rust")
    label(78,99,"Full","Sea")
    label(313,116,"Field","Sea")
    label(315,99,"Interaction","Rust")
    label(235,10,"Elapsed time in oscillator units","Slate")
    save("exchange")


if __name__=="__main__":
    exchange()
