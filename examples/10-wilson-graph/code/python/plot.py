"""Draw E10 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path
from math import pi, sin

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


def axis(x,y,w,h,xticks,yticks):
    for ratio,txt in yticks:
        Y=y+ratio*h
        line([(x,Y),(x+w,Y)])
        label(x-3,Y,txt,"Slate","east")
    for ratio,txt in xticks:
        X=x+w*ratio
        label(X,y-12,txt,"Slate")
    line([(x,y+h),(x,y),(x+w,y)],"Slate")


def wilson():
    start()
    label(160,154,r"\textbf{Chiral symmetry defect per edge}")
    axis(38,37,248,96,[(i/3.5,str(i)) for i in range(4)],[(0,"0"),(10/22,"10"),(20/22,"20")])
    for rid,color in ((0,"Sea"),(1,"Rust")):
        pts=[(38+248*r[2]/3.5,37+96*r[4]/22) for r in rows[rid::2]]
        line(pts,color+",thick")
        for a,b in pts: dot(a,b,color,2)
    label(162,10,"Proper edge length","Slate")
    label(376,123,r"\textbf{Wilson on}","Rust")
    label(376,103,r"$2/d$","Rust")
    label(376,75,r"\textbf{Wilson off}","Sea")
    label(376,55,"Zero","Sea")
    label(376,26,"16 radial samples","Slate")
    save("wilson")


if __name__=="__main__":
    wilson()
