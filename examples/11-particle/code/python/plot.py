# Definitions and notation for example 11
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
# Two alternatives. A flavor is an internal label of a particle. Call the two
# possibilities A and B. A wave packet is a localized combination of waves. The
# basis moves with the packet to remove its common free evolution.
# Scalar clock. A scalar assigns one real value to each spacetime event. Its
# change u_clock acts as elapsed time. gamma_loss is the loss rate per unit
# clock reading. Dephasing means loss of a stable relative wave angle, without
# changing the two flavor probabilities here.
# Analyzer. The analyzer compares two waves at relative angle delta_scan = 2 pi
# u_clock. A click means a positive reading. V = exp(-gamma_loss u_clock) is the
# fringe visibility, the difference between maximum and minimum click
# probabilities divided by their sum. A click has probability (1 + V
# cos(delta_scan))/2.
# State and purity. A density matrix stores probabilities on its diagonal and
# interference amplitudes elsewhere. Its eigenvalues are the probabilities in
# axes where the matrix is diagonal, here (1 + V)/2 and (1 - V)/2. Purity is
# their squared sum (1 + V^2)/2. A pure state has purity one.
# CSV means comma-separated values. A table row starts with the example number
# and the row index. The drawing maps the calculated columns to positions
# measured in printer points. TikZ is the drawing language used by the TeX
# typesetting program.
"""Draw E11 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Interval, 1 = Visibility, 2 = Click chance, 3 = Purity, 4 = Small eigenvalue.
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


# At k=0 a pure state clicks with certainty. At k=10 the analyzer has made half a
# turn. Its probability drops to 0.31606 while the visibility is still about 0.36788.
# The two columns measure different quantities.
def particle():
    start()
    label(177,154,r"\textbf{One-particle detection probability}")
    axis(35,37,284,97,[(i/4,f"{i/2:g}") for i in range(5)],[(0,"0"),(.5,"0.5"),(1,"1")])
    for sign in (-1,1):
        line([(35+142*t,37+97*(1+sign*v)/2) for t,v,*_ in rows],"Rust,dashed,thick")
    line([(35+142*r[0],37+97*r[2]) for r in rows],"Sea,very thick")
    label(177,10,"Scalar clock interval","Slate")
    label(395,126,r"\textbf{Phase scan}","Sea")
    label(395,108,"Solid line")
    label(395,78,r"\textbf{Envelope}","Rust")
    label(395,60,"Dashed limits")
    label(395,30,r"$V=\exp(-2{u_{\mathrm{clock}}})$","Slate")
    save("particle")


if __name__=="__main__":
    particle()
