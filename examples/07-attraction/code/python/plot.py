# Definitions and notation for example 7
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
# Shell and scales. A spherical layer of pressureless matter is labeled by blue
# fraction u_dust = sin(chi)^2, where chi is its angle from the center. S =
# L_dust (1 + s_dust u_dust) is a length. L_dust sets the central length. s_dust
# controls how the profile changes with composition.
# Tidal acceleration. A tide is relative acceleration per unit separation of
# neighboring freely falling particles. Positive stretches, negative squeezes.
# At maximum size b_tide = 1/(8 S^2). Each of two tangential rates K_perp equals
# -b_tide. The radial rate K_r equals b_tide (s_dust u_dust - 1)/(1 + 3 s_dust
# u_dust).
# Focusing. G is Newton's constant and rho is rest mass per proper volume. K_r +
# 2 K_perp = -4 pi G rho. At rest this is the volume acceleration divided by
# volume. The graph divides rates by b_tide, while the table gives the rates
# themselves.
# Weyl curvature. This part of spacetime curvature describes unequal distortions
# beyond the local density contribution. In C_abcd C^abcd, C is the Weyl tensor.
# Raise all four indices with the inverse metric and sum each repeated index
# over four coordinates. This gives (16/3)(K_r - K_perp)^2, in inverse fourth
# powers of length.
# CSV means comma-separated values. A table row starts with the example number
# and the row index. The drawing maps the calculated columns to positions
# measured in printer points. TikZ is the drawing language used by the TeX
# typesetting program.
"""Draw E7 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path
from math import pi, sin

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Fraction u_dust, 1 = Angular tide, 2 = Radial tide, 3 = Scaled density, 4 = Weyl square.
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
