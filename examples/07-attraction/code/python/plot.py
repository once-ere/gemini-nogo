"""Draw E7 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path
from math import pi, sin

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Fraction u, 1 = Angular tide, 2 = Radial tide, 3 = Scaled density, 4 = Weyl square.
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


# At k=8 the radial tide crosses zero. At k=16 it is positive, about 0.001984. Adding
# twice the angular tide gives about -0.025794, so radial stretching coexists with net
# focusing.
def tides():
    start()
    label(154,153,r"\textbf{Tidal response relative to attraction}")
    axis(41,38,230,95,[(0,"0"),(.5,"0.5"),(1,"1")],[(0,"$-1$"),(.4,"$-0.5$"),(.8,"0"),(1,"$0.25$")])
    line([(41,114),(271,114)],"Slate")
    line([(41,38),(271,38)],"Sea,very thick,dashed")
    pts=[(41+230*r[0],114+76*r[2]/abs(r[1])) for r in rows]
    line(pts,"Rust,very thick")
    dot(*pts[8],"Ink")
    label(156,10,"Composition fraction","Slate")
    label(368,128,r"\textbf{Radial}","Rust")
    label(368,109,"Stretch above zero")
    label(368,80,r"\textbf{Tangential}","Sea")
    label(368,62,"Squeeze everywhere")
    label(368,29,"Volume focuses","Slate")
    save("tides")


if __name__=="__main__":
    tides()
