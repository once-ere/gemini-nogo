# Definitions and notation for example 14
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
# Fermions. A fermion mode is a single available wave state, occupied zero or
# one times. Its mean occupation is the probability of finding it filled. Flavor
# labels A and B distinguish two internal states of equal mass.
# Momentum scale. x_mom is momentum divided by the warmer temperature expressed
# in energy units. k is the row number. n_plus = 1/(exp(x_mom) + 1) and n_minus
# = 1/(exp(2 x_mom) + 1) are thermal occupations of the sum and difference of
# the flavors at temperatures in the ratio two to one.
# Radiation source. The radiation column is 0.64 times 120 x_mom^3 (n_plus +
# n_minus) divided by [7 pi^4 (1 + 1/16)]. Its integral over all nonnegative
# momenta is the dimensionless radiation coefficient r_rad = 0.64. The cooler
# contribution has weight (1/2)^4 = 1/16. The integral includes the tail beyond
# the last row.
# Coherence. An off-diagonal entry of a density matrix gives an interference
# amplitude between different states. Visibility V measures the remaining
# contrast. Here V = 1/2 and coherence is V (n_plus - n_minus)/2. The energy
# depends on the sum, so it cannot determine this difference.
# CSV means comma-separated values. A table row starts with the example number
# and the row index. The drawing maps the calculated columns to positions
# measured in printer points. TikZ is the drawing language used by the TeX
# typesetting program.
"""Draw E14 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Momentum, 1 = Warmer, 2 = Cooler, 3 = Radiation, 4 = Coherence.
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


# At k=0 both occupations equal one half but the radiation weight vanishes. At k=4 the
# momentum is one and the coherence is 0.037435. The sampled range ends at 12. The
# full radiation integral also includes its tail.
def radiation():
    start()
    label(120,154,r"\textbf{Occupation per mode}")
    label(350,154,r"\textbf{Radiation per unit momentum}")
    xticks=[(i/3,str(4*i)) for i in range(4)]
    axis(36,37,174,96,xticks,[(0,"0"),(.5,"0.25"),(1,"0.5")])
    axis(274,37,174,96,xticks,[(0,"0"),(.5,"0.08"),(1,"0.16")])
    for i,c in [(1,"Sea,very thick"),(2,"Rust,very thick,dashed")]:
        line([(36+174*r[0]/12,37+192*r[i]) for r in rows],c)
    label(161,113,"Warmer","Sea")
    label(161,94,"Cooler","Rust")
    # Plot the integrand itself. A bin contribution would also include
    # the width in dimensionless momentum, here one quarter.
    pts=[(274+174*r[0]/12,37+600*r[3]) for r in rows]
    canvas.append(r"\fill[Sea!12] "+" -- ".join(f"({x:.4f},{y:.4f})" for x,y in pts+[(448,37)])+" -- cycle;")
    line(pts,"Sea,very thick")
    label(394,113,r"Area $=0.64$","Slate")
    label(394,96,"with tail","Slate")
    label(235,10,r"Dimensionless comoving momentum ${x_{\mathrm{mom}}}$","Slate")
    save("radiation")


if __name__=="__main__":
    radiation()
