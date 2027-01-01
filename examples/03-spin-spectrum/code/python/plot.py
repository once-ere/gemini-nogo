"""Draw E3 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Mode n, 1 = Gluing sign, 2 = Eigenvalue, 3 = Multiplicity, 4 = Energy.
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


# At k=0 and k=1 the spatial eigenvalue changes from +1.5 to -1.5. Each has two states
# and positive energy 2.5. Measuring the energy alone cannot distinguish these two
# gluing choices.
def levels():
    start()
    label(162,154,r"\textbf{Signed spatial eigenvalues}")
    axis(36,37,245,100,[(i/7,str(i)) for i in range(8)],[(0,"$-9$"),(.5,"0"),(1,"9")])
    for i in range(8):
        x=36+245*i/7
        for j,color in enumerate(("Sea","Rust")):
            y=87+50*rows[2*i+j][2]/9
            line([(x,87),(x,y)],color)
            dot(x,y,color)
    label(158,11,"Mode index","Slate")
    label(374,118,r"\textbf{Two spin choices}")
    label(374,94,r"$\epsilon=+1$","Sea")
    label(374,70,r"$\epsilon=-1$","Rust")
    label(374,41,"Same energy scale","Slate")
    save("levels")


if __name__=="__main__":
    levels()
