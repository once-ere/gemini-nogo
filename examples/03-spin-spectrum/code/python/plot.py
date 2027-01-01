# Definitions and notation for example 3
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
# Spinor and identification. A spinor is a wave with components that transform
# together under rotations. A full rotation reverses its sign. Represent each
# place by two opposite points of a unit three-sphere. The gluing sign
# epsilon_spin tells how to identify the spinor values there in the chosen
# frame.
# Frame and sign convention. Transport a basis by left multiplication on the
# sphere viewed as the group of unit quaternions. In this frame the spatial
# Dirac operator, the first derivative operator for spinors, acts on constant
# spinors as +3/2. Its derivative matrices are i times the three Pauli spin
# matrices, with i^2 = -1.
# Modes and spectrum. n = floor(k/2) labels a wave pattern. floor rounds down.
# Even k uses epsilon_spin = +1, odd k uses -1. An eigenvalue is the factor
# multiplying a pattern under the operator. Here lambda_n = epsilon_spin (-1)^n
# (n + 3/2). Its multiplicity (n + 1)(n + 2) counts independent patterns with
# this value.
# Energy. mu_mass is mass times the scale factor. Energy in conformal units is
# the positive square root of lambda_n^2 + mu_mass^2. Dividing by the scale
# factor gives the corresponding local energy. Squaring discards the sign.
# CSV means comma-separated values. A table row starts with the example number
# and the row index. The drawing maps the calculated columns to positions
# measured in printer points. TikZ is the drawing language used by the TeX
# typesetting program.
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
    label(374,94,r"${\epsilon_{\mathrm{spin}}}=+1$","Sea")
    label(374,70,r"${\epsilon_{\mathrm{spin}}}=-1$","Rust")
    label(374,41,"Same energy scale","Slate")
    save("levels")


if __name__=="__main__":
    levels()
