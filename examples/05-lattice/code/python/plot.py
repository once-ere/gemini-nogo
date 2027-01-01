# Definitions and notation for example 5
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
# Grid and momenta. A lattice is a regular grid. Here four Euclidean directions
# have positive squared lengths. Momentum angles u_grid run around a circle in
# each direction. A binary digit of k selects 0 or pi. The count h_corner is the
# number of pi choices.
# Kinetic term. A centered difference estimates a derivative from its two
# neighbors. On a wave it supplies a factor proportional to sin(u_grid). The
# table calls the sum of the four squared sines the kinetic norm. It is a
# squared length. It vanishes at all 16 corners.
# Zeros and doubling. A zero mode is a nonzero wave on which the massless
# operator gives zero. Extra low-energy patterns near distinct zeros are called
# doublers. The orientation (-1)^h_corner is the sign of the product of the four
# slopes of sine. Its sign tells whether the number of reversed directions is
# odd or even.
# Wilson term. W_Wilson is a momentum-dependent mass, the sum of 1 -
# cos(u_grid). At a corner W_Wilson = 2 h_corner. For Dirac matrix D_grid,
# D_grid dagger times D_grid equals the kinetic column plus W_Wilson^2, with the
# sum multiplying the identity matrix. Dagger means transpose and complex
# conjugation. Only the origin keeps zero mass.
# CSV means comma-separated values. A table row starts with the example number
# and the row index. The drawing maps the calculated columns to positions
# measured in printer points. TikZ is the drawing language used by the TeX
# typesetting program.
"""Draw E5 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Count h_corner, 1 = Orientation, 2 = Kinetic norm, 3 = Wilson mass, 4 = Squared norm.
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


# At k=0 the last column vanishes. At k=15 the kinetic norm still rounds to zero but
# the Wilson mass is 8, so the final value is 64. Check all 16 rows to find exactly
# one surviving zero.
def lattice():
    start()
    label(150,155,r"\textbf{How many corners have this weight?}")
    axis(29,36,241,96,[(i/4,str(i)) for i in range(5)],[(0,"0"),(.5,"3"),(1,"6")])
    for n in range(5):
        count=sum(int(r[0])==n for r in rows)
        x=29+n*241/4
        for j in range(count):
            dot(x,44+16*j,"Rust" if n%2 else "Sea",5)
    label(148,10,r"Number of $\pi$ components","Slate")
    for y,t,c in [(130,"8 positive orientations","Sea"),(110,"8 negative orientations","Rust"),
                  (81,"Naive zeros","Slate"),(62,"16 of 16","Ink"),(39,"Wilson zeros","Slate"),(20,"1 of 16","Ink")]:
        label(296,y,t,c,"west")
    save("corners")




if __name__=="__main__":
    lattice()
