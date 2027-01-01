# Definitions and notation for example 16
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
# Scale and time. a is size relative to the start. z_inv = 1/a is the inverse
# scale. The plotted horizontal coordinate is 1 - z_inv. A scalar clock is a
# physical field whose value labels time. Its reading changes more slowly per
# unit proper time as the universe expands.
# Expansion law. s_clock controls the clock energy, r_rad gives radiation
# strength and alpha_trace weights the quantum correction to the stress tensor
# trace. The dimensionless expansion rate h_rate is the smaller positive
# solution of h_rate^2 = s_clock^2/a^6 + r_rad/a^4 + alpha_trace h_rate^4.
# Elapsed clock reading. u_clock is the integral of s_clock/(a^4 h_rate) from
# size one to the final size. Equivalently integrate s_clock z_inv^2/h_rate from
# the final inverse scale to one. For positive radiation the latter integrand
# tends to s_clock/sqrt(r_rad) at zero. This limit explains why the reading can
# stay finite.
# Visibility. V = exp(-gamma_loss u_clock) is the remaining fraction of
# interference contrast. gamma_loss is the rate of phase loss. The three columns
# use different radiation strengths. Infinite proper time is represented only by
# a limiting row.
# CSV means comma-separated values. A table row starts with the example number
# and the row index. The drawing maps the calculated columns to positions
# measured in printer points. TikZ is the drawing language used by the TeX
# typesetting program.
"""Draw E16 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Inverse scale, 1 = Clock interval, 2 = Low radiation, 3 = Central case, 4 = High radiation.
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


# At k=0 each visibility is one. At k=32 the central clock interval tends to 0.693146
# and its contrast tends to 0.250001. This row represents the limit at infinite proper
# time.
def visibility():
    start()
    label(168,154,r"\textbf{Visibility as space expands}")
    axis(35,37,268,97,[(i/4,f"{i/4:g}") for i in range(5)],[(0,"0"),(.25,"0.25"),(.5,"0.5"),(.75,"0.75"),(1,"1")])
    for i,color,style in [(2,"Rust","dashed"),(3,"Sea","solid"),(4,"Ink","densely dotted")]:
        pts=[(35+268*(1-r[0]),37+97*r[i]) for r in rows]
        line(pts,color+",very thick,"+style)
        dot(*pts[-1],color)
    label(169,10,r"Expansion coordinate $1-1/a$","Slate")
    label(383,140,r"\textbf{Radiation}","Slate")
    label(383,124,"Late visibility","Slate")
    for y,i,c,r in [(96,4,"Ink","2.56"),(66,3,"Sea","0.64"),(36,2,"Rust","0.16")]:
        label(385,y,fr"$ {r}\quad\to\quad {rows[-1][i]:.4f}$",c)
    save("visibility")


if __name__=="__main__":
    visibility()
