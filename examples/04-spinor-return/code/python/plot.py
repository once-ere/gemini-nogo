"""Draw E4 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Energy, 1 = Real U11, 2 = Imaginary U11, 3 = Imaginary U21, 4 = Transfer.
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


# At k=0 the massless spinor transfers completely. At k=16 the amplitudes have
# magnitudes 0.8 and 0.6. Squaring and adding gives one. The second component carries
# 0.36 of the weight in this basis.
def transfer():
    start()
    label(158,155,r"\textbf{Transfer weight after one circuit}")
    axis(36,37,245,100,[(i/7,str(i)) for i in range(8)],[(0,"0"),(.5,"0.5"),(1,"1")])
    for i in range(8):
        x=36+245*i/7
        line([(x,37),(x,37+100*rows[16+i][4])],"Rust,line width=6pt")
        dot(x,37+100*rows[i][4],"Sea")
    label(158,11,"Mode index","Slate")
    label(374,124,r"\textbf{Mass parameter}")
    label(374,101,r"$\mu=0$  (dots)","Sea")
    label(374,80,r"$\mu=2$  (bars)","Rust")
    label(374,43,"First bar is 0.36","Slate")
    save("transfer")


if __name__=="__main__":
    transfer()
