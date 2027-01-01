# Definitions and notation for example 19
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
# Continuum and spectrum. A continuum has a continuous range of angular
# frequencies omega. The spectral density J_spec weights the squared coupling
# per frequency interval. In cutoff units it is (ln(2)/6) omega^5 exp(-omega).
# The cutoff sets the scale above which the exponential suppresses faster modes.
# Loss exponent. x_time is time times the cutoff frequency. For a difference of
# one between the two forces, chi_loss = ln(2) times [1 - Re((1 - i
# x_time)^(-4))]. Here i^2 = -1 and Re takes the real part of a complex number.
# ln is the natural logarithm.
# Visibility. V = exp(-chi_loss) is interference contrast divided by its initial
# value. Its rate of change equals minus V times the slope of chi_loss. A
# negative slope raises contrast while a nonnegative exponent keeps contrast at
# most one.
# Memory. Earlier forces affect later motion of the same field modes. Partial
# recovery of contrast can occur as their phases realign. The comparison model
# forgets a fixed fraction in each equal time step and gives 2^(-x_time).
# CSV means comma-separated values. A table row starts with the example number
# and the row index. The drawing maps the calculated columns to positions
# measured in printer points. TikZ is the drawing language used by the TeX
# typesetting program.
"""Draw E19 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Time, 1 = Exponent, 2 = Visibility, 3 = Slope, 4 = Constant rate.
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


# At k=8 the field model retains 0.39613. At k=16 it retains 0.48344. The constant-
# rate comparison keeps falling. The sign in the slope column explains the recovery
# without requiring negative probabilities.
def memory():
    start()
    label(163,153,r"\textbf{One-particle visibility}")
    axis(35,37,260,96,[(j/4,str(j)) for j in range(5)],[(0,"0"),(.5,"0.5"),(1,"1")])
    for idx,c in [(2,"Sea,very thick"),(4,"Rust,thick,dashed")]:
        line([(35+65*r[0],37+96*r[idx]) for r in rows],c)
    dot(87,37+96*rows[8][2])
    label(165,10,"Time in cutoff units","Slate")
    label(382,122,r"\textbf{Tidal continuum}","Sea")
    label(382,103,"Partial recovery")
    label(382,70,r"\textbf{Constant rate}","Rust")
    label(382,51,"Steady loss")
    label(382,23,r"Late tidal limit $1/2$","Slate")
    save("memory")


if __name__=="__main__":
    memory()
