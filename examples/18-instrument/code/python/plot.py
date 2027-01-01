# Definitions and notation for example 18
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
# Source and pointer. A source is a two-state system to be measured. A pointer
# is a second system whose final sign supplies a reading. Pauli matrix Z assigns
# +1 and -1 to the source alternatives. X swaps them. Mean Z is the plus
# probability minus the minus probability. Mean X probes interference.
# Strength. g_source and g_pointer set source and pointer coupling to a wave mode. For g_source
# = 1/4 the measurement strength m_read = sin(2 pi g_pointer) is the difference in
# plus-reading probabilities for definite source signs. The likelihoods are (1 +
# m_read)/2 and (1 - m_read)/2.
# Conditioning. With initial mean Z equal to 0.6, the chance of a plus reading
# is p_plus = (1 + 0.6 m_read)/2. Selected Z means the mean among runs with that
# reading, (0.6 + m_read)/(1 + 0.6 m_read). This calculation assumes that a
# reading has occurred. It does not explain why one particular result occurred.
# Disturbance and reversal. Average X includes both results. Divide by its
# initial value 0.8 to obtain the retained contrast v_keep. A sharp reading
# distinguishes the signs perfectly. In the reversal test a sharp measurement
# has p_plus equal to the initial plus weight and r_keep is the probability of
# no random projection of the memory. A projection keeps only the recorded
# alternative.
# CSV means comma-separated values. A table row starts with the example number
# and the row index. The drawing maps the calculated columns to positions
# measured in printer points. TikZ is the drawing language used by the TeX
# typesetting program.
"""Draw E18 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Coupling, 1 = Strength, 2 = Plus chance, 3 = Selected Z, 4 = Average X.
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


# At k=16 a plus reading has probability 0.71213 and leaves mean Z about 0.91774. At
# k=32 the readout is sharp. The unconditional X component vanishes. Divide X by 0.8
# for the retained contrast fraction.
def instrument():
    start()
    label(167,153,r"\textbf{Information and disturbance}")
    axis(34,37,265,96,[(0,"0"),(.5,"0.125"),(1,"0.25")],[(0,"0"),(.5,"0.5"),(1,"1")])
    for idx,c in [(1,"Sea,very thick"),(4,"Rust,thick,dashed")]:
        line([(34+1060*r[0],37+96*r[idx]/(.8 if idx==4 else 1)) for r in rows],c)
    dot(166.5,37+96/2**.5,"Ink")
    label(166,10,"Pointer coupling","Slate")
    label(382,128,r"\textbf{Readout strength}","Sea")
    label(382,110,"Solid line")
    label(382,78,r"\textbf{Retained contrast}","Rust")
    label(382,60,"Dashed line")
    label(382,27,"Equal at midpoint","Slate")
    save("instrument")


if __name__=="__main__":
    instrument()
