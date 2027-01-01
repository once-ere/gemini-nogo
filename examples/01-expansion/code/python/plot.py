# Definitions and notation for example 1
# Notation and units. k counts rows from zero. An underscore attaches a
# subscript. The entire name identifies the quantity. Neighboring factors
# multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square
# root. An equal sign states equality. A minus sign reverses a sign or
# subtracts. A unit is the reference used to measure a quantity.
# Angles and rates. pi is the ratio of circumference to diameter. A radian is an
# angle subtending one radius of arc. cos and sin give horizontal and vertical
# coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of
# change and an integral adds contributions over an interval. exp uses base e,
# about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan
# and inverse sine asin give the principal angles. A subscript plus or minus
# selects the named alternative.
# Dust and radiation. Dust means freely falling matter with negligible pressure.
# Radiation has pressure equal to one third of its energy density. A_dust and
# B_rad are positive lengths fixed by the conserved amount of dust and
# radiation. B_rad squared is proportional to radiation density times the fourth
# power of size.
# Clocks and size. a is the scale factor, the length of one unit on the spatial
# map. A comoving observer stays at fixed map coordinates. Proper time t is that
# observer's clock reading. Conformal time eta obeys dt = a d(eta) when light
# speed is one. A prime on a means derivative with respect to eta.
# Expansion and recollapse. a = A_dust (1 - cos(eta)) + B_rad sin(eta). Positive
# slope means growth. The slope changes from positive to negative at maximum
# size. atan is inverse tangent on the interval from minus pi/2 to pi/2.
# Friedmann constraint. The residual is a'^2 + a^2 - 2 A_dust a - B_rad^2. The
# gravity equation sets it to zero. A small computed value measures rounding
# error. The two a = 0 rows are limiting values, outside the spacetime.
# CSV means comma-separated values. A table row starts with the example number
# and the row index. The drawing maps the calculated columns to positions
# measured in printer points. TikZ is the drawing language used by the TeX
# typesetting program.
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
