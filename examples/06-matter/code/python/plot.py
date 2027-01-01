"""Draw E6 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path
from math import pi, sin

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Fraction u, 1 = Count w, 2 = Mass m, 3 = Radius, 4 = Radial scale.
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


# At k=8 the count is 4, the radius is about 2.828 and the radial scale is 8. At k=16
# the scale reaches 14. Its finite limit avoids dividing two vanishing geometric
# factors at the equator.
def matter():
    start()
    label(122,153,r"\textbf{Tagged rest mass}")
    label(353,153,r"\textbf{Reconstructed lengths}")
    for x in (32,265):
        axis(x,37,177,96,[(0,"0"),(.5,"0.5"),(1,"1")],[(0,"0"),(.5,"7"),(1,"14")])
    line([(32+177*u,37+96*w/14) for u,w,*_ in rows],"Sea,very thick")
    for index,color in [(3,"Sea"),(4,"Rust")]:
        pts=[(265+177*r[0],37+96*r[index]/14) for r in rows]
        line(pts,color+",very thick"+(",dashed" if index==4 else ""))
        dot(*pts[-1],color)
    label(121,10,"Composition fraction","Slate")
    label(304,10,"Radius","Sea")
    label(406,10,"Radial scale","Rust")
    save("matter")


if __name__=="__main__":
    matter()
