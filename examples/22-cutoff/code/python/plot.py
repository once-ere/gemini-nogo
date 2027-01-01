# Definitions and notation for example 22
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
# Cutoff. Lambda_cut is the maximum angular frequency included. A point
# quadrupole idealizes a directional mass moment with no spatial extent. Its
# coupling weight per frequency here is J_spec(omega) = omega^5/pi below the
# cutoff. The positive frequency argument of the response on the imaginary axis
# is set to one.
# Response. Integrate omega^6/(1 + omega^2) from zero to Lambda_cut. The raw
# column uses this normalization. Subtract Lambda_cut^5/5 - Lambda_cut^3/3 +
# Lambda_cut. These local terms correspond to responses involving only the
# current value and derivatives of the applied force. The remaining value is
# -atan(Lambda_cut), the negative inverse tangent.
# Switching. An abrupt rectangular force has sharp ends. A Gaussian at elapsed
# time t has the smooth bell shape exp(-t^2/2) in these units. For abrupt
# switching take the long-time limit before increasing the cutoff. The abrupt
# loss exponent is Lambda_cut^4/(4 pi).
# Visibility. A loss exponent chi_loss leaves a fraction exp(-chi_loss) of the
# original interference. The smooth exponent tends to one, while the abrupt one
# grows as the fourth power of cutoff. Removing terms from the response does not
# remove this physical loss of contrast.
# CSV means comma-separated values. A table row starts with the example number
# and the row index. The drawing maps the calculated columns to positions
# measured in printer points. TikZ is the drawing language used by the TeX
# typesetting program.
"""Draw E22 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Cutoff, 1 = Raw response, 2 = Remainder, 3 = Sudden loss, 4 = Smooth loss.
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


# From k=16 to k=32 the cutoff doubles. The sudden exponent grows by a factor of 16
# and the smooth exponent approaches one. An exponent of one means about 37 percent
# contrast remains.
def cutoff():
    start()
    label(120,153,r"\textbf{Loss exponent, sudden switch}")
    label(358,153,r"\textbf{Loss exponent, smooth switch}")
    for left,top,idx,c in [(45,340,3,"Sea"),(270,1,4,"Rust")]:
        axis(left,37,170,95,[(j/4,str(j*2)) for j in range(5)],[(0,"0"),(.5,f"{top/2:g}"),(1,str(top))])
        line([(left+170*r[0]/8,37+95*r[idx]/top) for r in rows],c+",very thick")
    label(113,111,"Quartic growth","Sea")
    label(381,96,"Converges to 1","Rust")
    label(236,10,"Frequency cutoff in common units","Slate")
    save("cutoff")


if __name__=="__main__":
    cutoff()
