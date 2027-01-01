# Definitions and notation for example 9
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
# Labels and clock. chi measures material angle from the center. A shell has
# composition u_dust = sin(chi)^2. L_dust fixes the central length and s_dust
# sets the mass profile. Dust time t is zero when all shells are at rest. The
# model keeps only -pi L_dust < t < pi L_dust.
# Crossing. A marginal sphere has zero outward fractional area growth along
# future light rays and negative inward growth. The family of such spheres forms
# a tube. For the chosen parameters the formal crossing time is t_A = (1 + 2
# u_dust)(pi - 2 chi + sin(2 chi)).
# Causal character. X_rad is radial distance per unit angle at fixed time. X_A
# is its value at crossing. The slope t_A' is change in crossing time per unit
# angle. In units with light speed one, positive X_A^2 - (t_A')^2 means the tube
# is spacelike. Nearby points along it cannot signal each other locally.
# Physical interval. Keep the contracting part with 0 < t_A < pi in the chosen
# units. The dashed continuation lies outside the model. Bisection locates a
# boundary by repeatedly halving an interval that brackets the crossing.
# CSV means comma-separated values. A table row starts with the example number
# and the row index. The drawing maps the calculated columns to positions
# measured in printer points. TikZ is the drawing language used by the TeX
# typesetting program.
"""Draw E9 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path
from math import pi, sin

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Angle chi, 1 = Time, 2 = Slope, 3 = Radial scale, 4 = Difference.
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


# At k=26 the time exceeds pi, excluding the point. At k=28 the time is about 2.267
# and the last column is positive. The physical boundary is spacelike there. Only k=27
# through 31 are inside the window.
def tube():
    start()
    label(166,153,r"\textbf{Time of first marginal sphere per shell}")
    x=lambda chi:36+261*chi*2/pi
    y=lambda t:35+100*t/5.5
    # Locate the descending crossing by bisection. The formal upper part is dashed.
    lo,hi=pi/4,pi/2
    for _ in range(60):
        q=(lo+hi)/2
        if (1+2*sin(q)**2)*(pi-2*q+sin(2*q))>pi: lo=q
        else: hi=q
    edge=(x(hi),y(pi))
    curve=[(x(r[0]),y(r[1])) for r in rows]
    inner=[edge]+curve[27:]
    canvas.append(r"\fill[Rust!15] "+" -- ".join(f"({a:.4f},{b:.4f})" for a,b in inner+[(297,y(pi))])+" -- cycle;")
    axis(36,35,261,100,[(0,"0"),(.5,r"$\pi/4$"),(1,r"$\pi/2$")],[(0,"0"),(pi/5.5,r"$\pi$"),(5/5.5,"5")])
    line([(36,y(pi)),(297,y(pi))],"Ink")
    line(curve[:27]+[edge],"Slate,dashed,thick")
    line(inner,"Rust,very thick")
    for a,b in (edge,inner[-1]):
        canvas.append(fr"\draw[Rust,fill=white] ({a},{b}) circle (2.4pt);")
    label(164,9,r"Material angle $\chi$","Slate")
    label(379,127,"Outside the model","Slate")
    label(379,111,"Dashed extension","Slate")
    label(379,79,"Trapped region","Rust")
    label(379,60,"Shaded wedge","Rust")
    label(379,28,"Time increases up","Ink")
    save("tube")


if __name__=="__main__":
    tube()
