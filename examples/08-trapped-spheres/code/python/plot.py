# Definitions and notation for example 8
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
# Shell clock. Dust is freely falling pressureless matter. Its composition
# fraction u_dust = sin(chi)^2 labels a shell at angle chi. L_dust sets the
# length unit and s_dust sets the profile. S = L_dust (1 + s_dust u_dust). asin
# gives the principal inverse sine.
# Areal radius. eta_shell is the phase relative to maximum size. Dust clock time
# is t = S (eta_shell + sin(eta_shell)). A sphere of area 4 pi R^2 has R = S
# sin(chi) (1 + cos(eta_shell)). The shell speed is dR/dt = -sin(chi)
# tan(eta_shell/2).
# Null expansions. Null means moving at light speed. Each expansion is
# fractional area change per unit advance of a light front, normalized to unit
# dust time at emission. theta_plus and theta_minus equal 2 (dR/dt plus or minus
# cos(chi))/R. Plus goes away from the center, minus toward it.
# Trapped or marginal. A future trapped sphere has both expansions negative. If
# the outward one is zero and the inward one negative, the sphere is marginal.
# Tiny computed values near zero require a mathematical sign check. This local
# test alone does not locate a global event horizon.
# CSV means comma-separated values. A table row starts with the example number
# and the row index. The drawing maps the calculated columns to positions
# measured in printer points. TikZ is the drawing language used by the TeX
# typesetting program.
"""Draw E8 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path
from math import pi, sin

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Phase, 1 = Time, 2 = Radius, 3 = Outward rate, 4 = Inward rate.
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


# At k=23 the outward expansion is analytically zero and the inward one is negative.
# This is a marginal sphere. At k=24 both are negative. A sign on a rounding error at
# k=23 cannot establish trapping.
def trapped():
    start()
    label(235,155,r"\textbf{Expansion of two future light fronts}")
    xx=lambda t:45+380*(t+3)/6
    yy=lambda v:87+270*v
    for x1,x2,fill in [(-3,rows[3][1],"Pale"),(rows[23][1],3,"Rust!12")]:
        canvas.append(fr"\fill[{fill}] ({xx(x1)},33) rectangle ({xx(x2)},141);")
    axis(45,33,380,108,[(j/6,str(j-3)) for j in range(7)],[(0,"$-0.2$"),(.5,"0"),(1,"0.2")])
    line([(45,87),(425,87)],"Slate")
    for idx,style in [(3,"Sea,very thick"),(4,"Rust,very thick,dashed")]:
        line([(xx(r[1]),yy(r[idx])) for r in rows],style)
    for k in (3,23):
        dot(xx(rows[k][1]),87,"Ink")
    label(237,126,"Outward","Sea")
    label(237,48,"Inward","Rust")
    label(235,8,"Dust time from maximum size","Slate")
    save("trapped")


if __name__=="__main__":
    trapped()
