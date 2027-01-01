# Definitions and notation for example 13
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
# Operators. I leaves the two components unchanged. Pauli matrix X swaps them
# and Z reverses the sign of the second. q_flavor = Z/2 assigns the two phase
# charges. Applying a matrix to its eigenstate multiplies that state by a
# number. The initial positive X eigenstate is an equal sum of both components.
# Energy. The Hamiltonian H_energy generates time evolution and represents
# energy. H_energy = 2 I is the control. Adding X/4 mixes the two flavors. The
# mean energy is the average predicted over repeated preparations.
# Phase loss. u_clock is elapsed scalar time. gamma_loss is the dephasing rate.
# X polarization, the mean sign of an X reading, decays as V = exp(-gamma_loss
# u_clock). The density matrix stores the state. It commutes with the
# Hamiltonian here, meaning either order of multiplication gives the same
# result.
# Deficit. The mixed mean energy is 2 + V/4. Its slope is -gamma_loss V/4 and
# the deficit is (1 - V)/4. Energy conservation would require another system to
# gain this amount. The unchanged clock supplies no such term.
# CSV means comma-separated values. A table row starts with the example number
# and the row index. The drawing maps the calculated columns to positions
# measured in printer points. TikZ is the drawing language used by the TeX
# typesetting program.
"""Draw E13 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Interval, 1 = Control, 2 = Mixed energy, 3 = Rate, 4 = Deficit.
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


# At k=16 the mixed energy is about 2.03383. Subtract it from the initial 2.25 to
# recover a deficit of 0.21617. The nonzero deficit is the expected outcome of this
# deliberately incompatible model.
def energy():
    start()
    label(172,154,r"\textbf{Mean energy of the two-level system}")
    axis(45,37,254,96,[(i/3,f"{i/2:g}") for i in range(4)],[(0,"2"),(.4,"2.1"),(.8,"2.2"),(1,"2.25")])
    line([(45,37),(299,37)],"Sea,very thick")
    line([(45+254*t/1.5,37+384*(e-2)) for t,_,e,*_ in rows],"Rust,very thick")
    line([(45,133),(299,133)],"Ink,dashed")
    label(380,129,"Initial energy","Slate")
    label(380,113,"with mixing","Slate")
    label(380,79,r"\textbf{Mixing present}","Rust")
    label(380,60,"Energy falls","Rust")
    label(380,28,r"\textbf{No mixing}","Sea")
    label(172,10,"Scalar clock interval","Slate")
    save("energy")


if __name__=="__main__":
    energy()
