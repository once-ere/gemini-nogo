# Definitions and notation for example 12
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
# Two packets. A fermion is a particle for which exchanging two identical
# particles reverses the wave amplitude's sign. Each of two localized packets
# holds one fermion. Its two possible internal labels A and B carry numerical
# charges +1/2 and -1/2 that control how phases rotate.
# Paired alternatives. Write the left label first. Matching compares AA with BB,
# whose charges sum to +1 and -1. Opposite compares AB with BA, each of total
# charge zero. The plus sign between alternatives means coherent addition of
# amplitudes, each weighted by 1/sqrt(2) for a normalized equal pair.
# Contrast. u_clock is elapsed scalar clock reading. gamma_loss sets the
# dephasing rate. One shared random phase multiplies interference by
# exp(-gamma_loss u_clock times the squared total charge difference).
# Independent phases instead add the two squared local differences. Visibility V
# is the remaining fraction of initial contrast.
# Negativity. Each occupied packet acts as a qubit, a two-state system.
# Transpose the density matrix in just the right label. The sum of absolute
# values of its negative eigenvalues measures entanglement. For the matching
# state this equals half its visibility. Sixteen occupations count all empty or
# filled choices for four single-particle states.
# CSV means comma-separated values. A table row starts with the example number
# and the row index. The drawing maps the calculated columns to positions
# measured in printer points. TikZ is the drawing language used by the TeX
# typesetting program.
"""Draw E12 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Interval, 1 = Matching, 2 = Opposite, 3 = Independent, 4 = Negativity.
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
    # draw.tex contains the definitions and reads this TikZ file directly.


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


# At k=8 the matching pair retains about 0.13534. Opposite arrangements keep unit
# visibility. Independent disturbances leave 0.36788. The matching pair's negativity
# is half its remaining contrast.
def pairs():
    start()
    label(170,154,r"\textbf{Visibility of two occupied modes}")
    axis(34,37,271,97,[(i/4,f"{i/4:g}") for i in range(5)],[(0,"0"),(.5,"0.5"),(1,"1")])
    for i,c in [(1,"Rust,very thick"),(2,"Sea,very thick"),(3,"Ink,thick,dashed")]:
        line([(34+271*r[0],37+97*r[i]) for r in rows],c)
    label(169,10,"Scalar clock interval","Slate")
    label(384,133,r"\textbf{Opposite flavors}","Sea")
    label(384,115,r"$AB+BA$")
    label(384,84,"Independent phases","Ink")
    label(384,68,"Dashed line","Slate")
    label(384,40,r"\textbf{Matching flavors}","Rust")
    label(384,22,r"$AA+BB$")
    save("pairs")


if __name__=="__main__":
    pairs()
