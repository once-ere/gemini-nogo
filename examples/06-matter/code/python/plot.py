# Definitions and notation for example 6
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
# Material labels. Dust means freely falling matter with negligible pressure. A
# shell collects particles with the same composition. The blue fraction u_dust
# is the share carrying one of two conserved tags. The angle chi runs from the
# center to the equator, with u_dust = sin(chi)^2.
# Mass and distance. Use light speed one. G is Newton's gravitational constant.
# L_dust is the central length and s_dust controls the density profile. S =
# L_dust (1 + s_dust u_dust). w_dust is G times the rest mass per unit chi. It
# equals L_dust u_dust (3 + 5 s_dust u_dust).
# Enclosed mass. m_enc is gravitational mass expressed as a length. Integrate
# w_dust cos(chi) over chi from the center to obtain S sin(chi)^3. The cosine
# distinguishes this mass from the sum of rest masses.
# Geometry at rest. A sphere of areal radius R has area 4 pi R^2. At maximum
# size R_0 = 2 S sin(chi). X_rad times a small change in chi gives proper radial
# distance. X_rad = 2 L_dust (1 + 3 s_dust u_dust) there, including its
# continuous limit at the equator.
# CSV means comma-separated values. A table row starts with the example number
# and the row index. The drawing maps the calculated columns to positions
# measured in printer points. TikZ is the drawing language used by the TeX
# typesetting program.
"""Draw E6 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path
from math import pi, sin

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Fraction u_dust, 1 = Count w_dust, 2 = Mass m_enc, 3 = Radius, 4 = Radial scale.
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


# At k=8 the count is 4, the radius is about 2.828 and the radial scale is 8. At k=16
# the scale reaches 14. Its finite limit avoids dividing two vanishing geometric
# factors at the equator.
def matter():
    start()
    label(122,153,r"\textbf{Scaled rest mass per radian}")
    label(353,153,r"\textbf{Reconstructed lengths}")
    for x in (32,265):
        axis(x,37,177,96,[(0,"0"),(.5,"0.5"),(1,"1")],[(0,"0"),(.5,"7"),(1,"14")])
    # The sampled ordinate is Newton's constant times the derivative of
    # rest mass with respect to shell angle. Horizontal position is fraction.
    line([(32+177*u,37+96*w/14) for u,w,*_ in rows],"Sea,very thick")
    for index,color in [(3,"Sea"),(4,"Rust")]:
        pts=[(265+177*r[0],37+96*r[index]/14) for r in rows]
        line(pts,color+",very thick"+(",dashed" if index==4 else ""))
        dot(*pts[-1],color)
    label(121,10,"Composition fraction","Slate")
    label(304,10,"Radius","Sea")
    label(406,10,"Radial scale","Rust")
    save("matter")


if __name__=="__main__":
    matter()
