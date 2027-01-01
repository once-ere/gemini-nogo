# Definitions and notation for example 21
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
# Geometry. A quadrupole describes the directional part of the second moment of
# mass after removing its direction-independent part. Parallel devices have
# aligned axes. d_sep is separation and omega is angular frequency. With light
# speed one, x_sep = omega d_sep is the phase across that separation.
# Projection. Retain the part perpendicular to the wave direction and subtract
# its average diagonal component in that plane. This is the transverse traceless
# projection. For direction cosine mu_dir relative to the separation axis its
# averaged weight is (1 + 6 mu_dir^2 + mu_dir^4)/8.
# Correlation. B_corr is the weighted average of cos(x_sep mu_dir), divided by
# the same integral with cosine replaced by one. The two normalized collective
# responses have eigenvalues 1 + B_corr and 1 - B_corr. Their smaller value is 1
# - abs(B_corr), where abs means absolute value.
# Contrast. Matching means the two changes have the same sign. Opposite means
# reversed signs. Remaining interference fractions are 2^(-2(1 + B_corr)) and
# 2^(-2(1 - B_corr)), respectively. The one least affected depends on the sign
# of the correlation.
# CSV means comma-separated values. A table row starts with the example number
# and the row index. The drawing maps the calculated columns to positions
# measured in printer points. TikZ is the drawing language used by the TeX
# typesetting program.
"""Draw E21 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Separation, 1 = Correlation, 2 = Matching, 3 = Opposite, 4 = Small eigenvalue.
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


# At k=0 the opposite pair keeps all contrast. At k=8 the devices are half a
# wavelength apart and the correlation is negative. Matching changes now keep more
# contrast. A tiny negative eigenvalue at zero distance is roundoff.
def distance():
    start()
    label(116,153,r"\textbf{Field correlation}")
    label(351,153,r"\textbf{Pair visibility}")
    ticks=[(0,"0"),(.25,r"$\pi$"),(.5,r"$2\pi$"),(.75,r"$3\pi$"),(1,r"$4\pi$")]
    axis(38,37,174,96,ticks,[(0,"$-0.6$"),(3/8,"0"),(1,"1")])
    axis(269,37,174,96,ticks,[(0,"0"),(.25,"0.25"),(1,"1")])
    line([(38+174*j/32,73+60*r[1]) for j,r in enumerate(rows)],"Ink,thick")
    for idx,c in [(2,"Sea,very thick"),(3,"Rust,thick,dashed")]:
        line([(269+174*j/32,37+96*r[idx]) for j,r in enumerate(rows)],c)
    label(391,119,"Opposite","Rust")
    label(391,101,"Matching","Sea")
    label(235,10,r"Separation in phase units ${x_{\mathrm{sep}}}=\omega {d_{\mathrm{sep}}}$","Slate")
    save("distance")


if __name__=="__main__":
    distance()
