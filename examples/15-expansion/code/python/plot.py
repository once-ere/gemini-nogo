# Definitions and notation for example 15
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
# Scale and rate. a is the ratio of present to initial size. H is its fractional
# change per unit proper time t. L_clock is the reference length, also a time
# when light speed is one. h_rate = L_clock H is dimensionless. The derivative
# column uses time t/L_clock.
# Classical sources. The scalar clock is a field whose changing value measures
# time. Its strength s_clock and the radiation weight r_rad give D_source =
# s_clock^2/a^6 + r_rad/a^4. The classical expanding solution is h_classical =
# sqrt(D_source), the positive square root.
# Trace anomaly. The classical massless Dirac field used here has zero stress
# tensor trace, a signed sum of energy density and pressures. The quantum
# average can have a curvature contribution. In this model its coefficient
# alpha_trace gives h_rate^2 = D_source + alpha_trace h_rate^4.
# Physical solution. Choose the root continuous at zero correction. Fixed-point
# iteration repeatedly substitutes the previous estimate. The spatial Einstein
# equation relates acceleration to pressure. The last column is 10^6
# (h_rate/h_classical - 1) in parts per million, abbreviated ppm.
# CSV means comma-separated values. A table row starts with the example number
# and the row index. The drawing maps the calculated columns to positions
# measured in printer points. TikZ is the drawing language used by the TeX
# typesetting program.
"""Draw E15 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Scale a, 1 = Rate h_rate, 2 = Derivative, 3 = Classical rate, 4 = Increase.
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


# At k=0 the upward correction is about 11.6102 ppm. At k=8 the size doubles and the
# correction falls to 0.5297 ppm. The negative time derivative indicates that the
# expansion rate is falling.
def expansion():
    start()
    label(117,154,r"\textbf{Expansion rate}")
    label(353,154,r"\textbf{Increase in parts per million}")
    for left,idx,scale in [(36,1,1.01),(270,4,12)]:
        ticks=[(x/scale,str(x)) for x in ([0,0.5,1] if idx==1 else [0,6,12])]
        axis(left,37,174,96,[(i/4,str(i+1)) for i in range(5)],ticks)
        color="Sea" if idx==1 else "Rust"
        pts=[(left+174*(r[0]-1)/4,37+96*r[idx]/scale) for r in rows]
        line(pts,color+",very thick")
        for x,y in pts[::4]:
            dot(x,y,color,2.2)
    label(130,114,r"${h_{\mathrm{rate}}}={L_{\mathrm{clock}}}H$","Sea")
    label(382,111,r"$10^6({h_{\mathrm{rate}}}/{h_{\mathrm{classical}}}-1)$","Rust")
    label(235,10,r"Scale factor $a$","Slate")
    save("expansion")


if __name__=="__main__":
    expansion()
