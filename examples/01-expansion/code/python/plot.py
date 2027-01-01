"""Draw E1 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Conformal time, 1 = Size, 2 = Slope, 3 = Age, 4 = Residual.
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


# At k=32 the size reaches 8 and the derivative vanishes. At k=64 the size tends to
# zero after 21.2858 proper time units. Both singular endpoints are limits. A tiny
# final residual tests the expansion constraint.
def history():
    start()
    label(162,154,r"\textbf{Size through one lifetime}")
    axis(32,37,262,99,[(0,"0"),(.5,"2.214"),(1,"4.429")],[(0,"0"),(.5,"4"),(1,"8")])
    label(160,10,r"Conformal time $\eta$","Slate")
    pts=[(32+262*i/64,37+99*r[1]/8) for i,r in enumerate(rows)]
    line(pts,"Sea,very thick")
    line([(163,37),(163,136)],"Rust,dashed")
    dot(163,136,"Rust")
    for i in [0,64]:
        x,y=pts[i]
        canvas.append(fr"\draw[Sea,thick,fill=white] ({x},{y}) circle (3pt);")
    for y,t,c in [(131,r"\textbf{Maximum size}","Rust"),(111,r"$a=8,\ a'=0$","Ink"),
                  (81,r"\textbf{Proper lifetime}","Sea"),(61,r"$21.286$ length units","Ink"),
                  (30,"Open ends are limits","Slate")]:
        label(315,y,t,c,"west")
    save("history")




if __name__=="__main__":
    history()
