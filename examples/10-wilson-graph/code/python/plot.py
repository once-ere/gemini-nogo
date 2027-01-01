# Definitions and notation for example 10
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
# Geodesic edge. An edge joins two points along a locally straight spatial path.
# chi is its endpoint angle. With central length L_dust = 1 and density
# parameter s_dust = 2, integrating radial distance per angle gives d_edge = 8
# chi - 3 sin(2 chi). j_edge = floor(k/2) + 1 counts distances. floor rounds
# down.
# Dirac matrix. A spinor is a column of amplitudes transformed by rotations. In
# axes carried parallel along the edge, gamma_n is the four-component derivative
# matrix in its direction. I is the identity. The link between distinct sites
# D_edge = (gamma_n - r_W I)/(2 d_edge) couples the two endpoints. The Wilson
# coefficient r_W adds a scalar term.
# Chirality. gamma_5 distinguishes the two handed parts of a spinor. Ordinary
# chiral symmetry requires gamma_5 D_edge + D_edge gamma_5 = 0. The left side is
# the anticommutator. It measures failure of this condition when nonzero.
# Matrix sizes. The Frobenius norm is the square root of the sum of squared
# absolute entries. It gives sqrt(1 + r_W^2)/d_edge for the link and 2
# abs(r_W)/d_edge for the anticommutator. sqrt means positive square root and
# abs means absolute value.
# CSV means comma-separated values. A table row starts with the example number
# and the row index. The drawing maps the calculated columns to positions
# measured in printer points. TikZ is the drawing language used by the TeX
# typesetting program.
"""Draw E10 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path
from math import pi, sin

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Angle chi, 1 = Coefficient r_W, 2 = Distance d_edge, 3 = Link norm, 4 = Chiral defect.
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


# At k=0 and k=1 the length is unchanged. The last column goes from zero to about
# 20.2742 when the Wilson coefficient becomes one. This tests one edge at a time and
# makes no claim about the entire spectrum.
def wilson():
    start()
    label(160,154,r"\textbf{Chiral symmetry defect per edge}")
    axis(38,37,248,96,[(i/3.5,str(i)) for i in range(4)],[(0,"0"),(10/22,"10"),(20/22,"20")])
    for rid,color in ((0,"Sea"),(1,"Rust")):
        pts=[(38+248*r[2]/3.5,37+96*r[4]/22) for r in rows[rid::2]]
        line(pts,color+",thick")
        for a,b in pts: dot(a,b,color,2)
    label(162,10,"Proper edge length","Slate")
    label(376,123,r"\textbf{Wilson on}","Rust")
    label(376,103,r"$2/{d_{\mathrm{edge}}}$","Rust")
    label(376,75,r"\textbf{Wilson off}","Sea")
    label(376,55,"Zero","Sea")
    label(376,26,"16 radial samples","Slate")
    save("wilson")


if __name__=="__main__":
    wilson()
