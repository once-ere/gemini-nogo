# Definitions and notation for example 4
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
# Components and modes. A spinor is a wave with components mixed by spin
# rotations. The two entries here are amplitudes in a chosen pair of basis
# states. n labels a wave pattern. epsilon_spin is the gluing sign relating
# spinors at opposite representatives of one place. The signed spatial frequency
# is lambda_n = epsilon_spin (-1)^n (n + 3/2).
# Evolution. mu_mass is mass times the scale factor. The Hamiltonian is the
# matrix that generates time evolution. Its diagonal is (mu_mass, -mu_mass) and
# both other entries equal lambda_n. Its positive energy E_n is the square root
# of lambda_n^2 + mu_mass^2.
# Return. One circuit lasts pi in conformal time, the time light measures on the
# unit map. U_n propagates the coefficients of mode n. Its column labels U11 and
# U21 give the first and second final coefficients for input (1,0). With i^2 =
# -1 they equal cos(pi E_n) - i mu_mass sin(pi E_n)/E_n and -i lambda_n sin(pi
# E_n)/E_n.
# Transfer weight. For real components x_real and x_imag of a complex amplitude
# x_real + i x_imag, squared magnitude is x_real^2 + x_imag^2. The two weights
# sum to one. The second weight depends on the choice of basis. It does not
# count newly created particles.
# CSV means comma-separated values. A table row starts with the example number
# and the row index. The drawing maps the calculated columns to positions
# measured in printer points. TikZ is the drawing language used by the TeX
# typesetting program.
"""Draw E4 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Energy, 1 = Real U11, 2 = Imaginary U11, 3 = Imaginary U21, 4 = Transfer.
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


# At k=0 the massless spinor transfers completely. At k=16 the amplitudes have
# magnitudes 0.8 and 0.6. Squaring and adding gives one. The second component carries
# 0.36 of the weight in this basis.
def transfer():
    start()
    label(158,155,r"\textbf{Transfer weight after one circuit}")
    axis(36,37,245,100,[(i/7,str(i)) for i in range(8)],[(0,"0"),(.5,"0.5"),(1,"1")])
    for i in range(8):
        x=36+245*i/7
        line([(x,37),(x,37+100*rows[16+i][4])],"Rust,line width=6pt")
        dot(x,37+100*rows[i][4],"Sea")
    label(158,11,"Mode index","Slate")
    label(374,124,r"\textbf{Mass parameter}")
    label(374,101,r"${\mu_{\mathrm{mass}}}=0$  (dots)","Sea")
    label(374,80,r"${\mu_{\mathrm{mass}}}=2$  (bars)","Rust")
    label(374,43,"First bar is 0.36","Slate")
    save("transfer")


if __name__=="__main__":
    transfer()
