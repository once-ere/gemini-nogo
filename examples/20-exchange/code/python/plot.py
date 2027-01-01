# Definitions and notation for example 20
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
# Matter and field. The excited matter state lies 1.2 energy units above its
# ground state. A quantum is one excitation of the wave oscillator. Vacuum means
# zero quanta. t_mode measures time in inverse angular frequency units. A
# transition exchanges energy between matter, field and coupling.
# Interaction. X swaps the two matter levels. b lowers oscillator occupation,
# and its adjoint b dagger raises it. The term 0.2 X (b + b dagger) links
# neighboring occupation numbers with opposite matter states. The interaction
# column is its mean energy.
# Truncation. Parity here fixes the matter level from whether occupation is even
# or odd. The calculation keeps 32 states numbered 0 through 31. Diagonalizing a
# matrix means finding independent patterns with definite energy. Repeating with
# 40 states checks sensitivity to the cutoff.
# Rotating-wave approximation. Keep only transitions that conserve the number of
# matter plus field excitations. Starting excited in vacuum leaves two states.
# The full model also allows both systems to gain or lose a quantum together.
# The ground-state probability times 1.2 must equal field plus interaction
# energy for this initial state.
# CSV means comma-separated values. A table row starts with the example number
# and the row index. The drawing maps the calculated columns to positions
# measured in printer points. TikZ is the drawing language used by the TeX
# typesetting program.
"""Draw E20 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Time, 1 = Ground chance, 2 = Two-state result, 3 = Field energy, 4 = Interaction.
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


# At k=24 the ground probability is about 0.70022. Multiplying by 1.2 gives 0.84026,
# equal to the last two fields added together. The two-state approximation
# overestimates the transition probability.
def exchange():
    start()
    label(118,153,r"\textbf{Transition probability}")
    label(351,153,r"\textbf{Energy balance}")
    ticks=[(j/3,str(j*2)) for j in range(4)]
    for left,top in [(34,.8),(267,1)]:
        axis(left,37,179,96,ticks,[(0,"0"),(.5,str(top/2)),(1,f"{top:g}")])
    for idx,col in [(2,"Rust,thick,dashed"),(1,"Sea,very thick")]:
        line([(34+179*r[0]/6,37+120*r[idx]) for r in rows],col)
    for i,c in [(3,"Sea,very thick"),(4,"Rust,thick,dashed")]:
        line([(267+179*r[0]/6,37+96*r[i]) for r in rows],c)
    label(86,116,"Simplified","Rust")
    label(78,99,"Full","Sea")
    label(313,116,"Field","Sea")
    label(315,99,"Interaction","Rust")
    label(235,10,"Elapsed time in oscillator units","Slate")
    save("exchange")


if __name__=="__main__":
    exchange()
