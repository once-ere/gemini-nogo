"""Draw E9 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path
from math import pi, sin

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Angle x, 1 = Time, 2 = Slope, 3 = Radial scale, 4 = Difference.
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


# At k=26 the time exceeds pi, excluding the point. At k=28 the time is about 2.267
# and the last column is positive. The physical boundary is spacelike there. Only k=27
# through 31 are inside the window.
def tube():
    start()
    label(166,153,r"\textbf{Time of first marginal sphere per shell}")
    x=lambda chi:36+261*chi*2/pi
    y=lambda t:35+100*t/5.5
    # Locate the descending crossing by bisection. The formal upper part is dashed.
    lo,hi=pi/4,pi/2
    for _ in range(60):
        q=(lo+hi)/2
        if (1+2*sin(q)**2)*(pi-2*q+sin(2*q))>pi: lo=q
        else: hi=q
    edge=(x(hi),y(pi))
    curve=[(x(r[0]),y(r[1])) for r in rows]
    inner=[edge]+curve[27:]
    canvas.append(r"\fill[Rust!15] "+" -- ".join(f"({a:.4f},{b:.4f})" for a,b in inner+[(297,y(pi))])+" -- cycle;")
    axis(36,35,261,100,[(0,"0"),(.5,r"$\pi/4$"),(1,r"$\pi/2$")],[(0,"0"),(pi/5.5,r"$\pi$"),(5/5.5,"5")])
    line([(36,y(pi)),(297,y(pi))],"Ink")
    line(curve[:27]+[edge],"Slate,dashed,thick")
    line(inner,"Rust,very thick")
    for a,b in (edge,inner[-1]):
        canvas.append(fr"\draw[Rust,fill=white] ({a},{b}) circle (2.4pt);")
    label(164,9,r"Material angle $\chi$","Slate")
    label(379,127,"Outside the model","Slate")
    label(379,111,"Dashed extension","Slate")
    label(379,79,"Trapped region","Rust")
    label(379,60,"Shaded wedge","Rust")
    label(379,28,"Time increases up","Ink")
    save("tube")


if __name__=="__main__":
    tube()
