# Definitions and notation for example 17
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
# Mode and vacuum. A mode is one independent wave pattern, modeled as an
# oscillator. Its vacuum is the lowest energy state with zero excitations.
# Occupation is the mean excitation count. One energy unit equals the energy of
# one excitation. t_mode is physical time times the mode's angular frequency.
# Source and pointer. The source is the system being measured. The pointer
# stores the response. Each has two states. Pauli matrices X, Y and Z measure
# signs along three axes. X swaps the states, Z changes the second sign, and Y
# swaps the two amplitudes and multiplies the new first by -i and second by i,
# where i^2 = -1. A positive X pointer has equal amplitudes in the Z basis.
# Displacement. A branch means one source and pointer sign combination. One
# branch drives the field while the other stays in vacuum. The complex
# displacement is a coordinate of the driven wave in the plane of two oscillator
# components. Its squared magnitude gives that branch's occupation.
# Reading. The overlap is the magnitude of the inner product of the two possible
# field states. It equals one when they coincide. The signal is the mean
# negative Y reading of the pointer. A relative phase, or difference of wave
# angles, can survive a return to vacuum. Interaction energy is stored in the
# coupling between systems.
# CSV means comma-separated values. A table row starts with the example number
# and the row index. The drawing maps the calculated columns to positions
# measured in printer points. TikZ is the drawing language used by the TeX
# typesetting program.
"""Draw E17 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Time, 1 = Occupation, 2 = Interaction, 3 = Overlap, 4 = Signal.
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


# At k=16 the mode carries 0.5 energy units and the interaction carries -0.5. At k=32
# the field returns to vacuum while the pointer signal reaches one. A near-zero
# occupation at that row is expected.
def mode():
    start()
    label(117,153,r"\textbf{One orbit of the field}")
    # The positive branch displacement is (exp(-i t_mode) - 1)/2.
    # Its real part is -2 times the mean occupation. The circle of radius
    # 1/2 fixes the magnitude of the imaginary part. Its sign reverses
    # halfway through the orbit. Both axes have 100 points per unit.
    line([(42,88),(197,88)],"Slate,->")
    line([(170,26),(170,147)],"Rule")
    arc=[(170-200*r[1],88-100*r[1]**.5*(max(0,2-4*r[1]))**.5*(1 if i<=16 else -1)) for i,r in enumerate(rows)]
    line(arc,"Sea,very thick")
    dot(*arc[0],"Rust",3)
    label(189,74,"0","Slate")
    label(55,74,"$-1$","Slate")
    line(arc[6:9],"Sea,very thick,->")
    label(116,11,"Complex displacement","Slate")
    label(345,153,r"\textbf{Mean count and signal}")
    axis(260,37,182,96,[(0,"0"),(.5,r"$\pi$"),(1,r"$2\pi$")],[(0,"0"),(.5,"0.5"),(1,"1")])
    for idx,c in [(1,"Sea,thick,dashed"),(4,"Rust,very thick")]:
        line([(260+182*i/32,37+96*r[idx]) for i,r in enumerate(rows)],c)
    # The signal rises to one. The occupation peaks at one half and
    # vanishes again. Label both in the free space above the early orbit.
    label(309,120,"Signal (solid)","Rust")
    label(313,105,"Count (dashed)","Sea")
    label(351,10,"Oscillator phase in radians","Slate")
    save("mode")


if __name__=="__main__":
    mode()
