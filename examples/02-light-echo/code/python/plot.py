# Definitions and notation for example 2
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
# Spatial identification. On the unit three-sphere, opposite points q and -q
# represent the same physical place. They are two lifts, or representatives, of
# that place. Light travels half a great circle, angle pi, between them. Each
# ray returns at a later time.
# Time and size. a is the scale converting map lengths to physical lengths.
# Conformal time eta counts light travel on the unit map. Proper time t is
# wristwatch time, with dt = a d(eta). A_dust and B_rad are lengths set by
# pressureless matter and radiation. The size is A_dust (1 - cos(eta)) + B_rad
# sin(eta).
# Emission phase. phi_echo = atan(A_dust/B_rad) is the principal inverse tangent
# of the ratio. The offset d_echo equals the launch value of eta minus phi_echo.
# Add pi to launch time in conformal units to get return time.
# Redshift and delay. a_launch is the size at emission and a_return is the size
# at reception. z_red = a_return/a_launch - 1 is the fractional change in
# wavelength. Positive means stretching. The delay is the integral of a over the
# light trip in conformal time. Its value alone need not fix the redshift.
# CSV means comma-separated values. A table row starts with the example number
# and the row index. The drawing maps the calculated columns to positions
# measured in printer points. TikZ is the drawing language used by the TeX
# typesetting program.
"""Draw E2 using its recorded Python values. All coordinates are TeX points."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Offset, 1 = Launch size, 2 = Return size, 3 = Redshift, 4 = Delay.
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


# Antipodal points in the covering sphere identify the same place. The second panel
# separates emission and reception in time.
def topology():
    start()
    label(105,154,r"\textbf{One spatial circuit}")
    canvas.append(r"""\fill[Pale] (108,87) circle (46);
\draw[Sea,thick] (108,87) circle (46);
\draw[Sea,dashed] (62,87) arc (180:0:46 and 13);
\draw[Sea,very thick,->] (62,87) arc (180:312:46 and 13);
\draw[Sea,very thick] (108,74) arc (270:360:46 and 13);""")
    dot(62,87,"Rust"); dot(154,87,"Rust")
    label(53,87,r"$q$","Rust","east"); label(163,87,r"$-q$","Rust","west")
    label(107,21,"One place, two lifts","Slate")
    line([(214,16),(214,154)])
    label(343,154,r"\textbf{Two different events}")
    line([(262,26),(262,135)],"Slate,->")
    label(256,131,r"$\eta$","Slate","east")
    line([(268,38),(405,38)],"Rule,dashed")
    line([(293,118),(431,118)],"Rule,dashed")
    line([(293,26),(293,133)],"Sea,thick")
    line([(405,26),(405,133)],"Sea,thick")
    line([(293,38),(405,118)],"Rust,very thick,->")
    dot(293,38,"Rust"); dot(405,118,"Rust")
    label(302,26,"send","Rust"); label(404,131,"receive","Rust")
    label(331,97,"light","Rust")
    label(343,10,"Same observer at both edges","Slate")
    save("identification")


# At k=7 the return size exceeds the launch size, stretching the wavelength. At k=15
# both sizes equal 3. The color shift vanishes even though the observer waits about
# 19.4248 time units.
def echo():
    start()
    for x,heading in [(32,"Sizes at send and return"),(275,"Elapsed proper time")]:
        label(x+84,155,r"\textbf{"+heading+"}")
        ticks=[(0,r"$-0.60$"),(.5,"0"),(1,r"$0.60$")]
        axis(x,39,166,91,ticks,[(0,"0"),(.5,"3"),(1,"6")] if x==32 else [(0,"17.5"),(.5,"18.5"),(1,"19.5")])
    # Horizontal coordinates are offsets d, with outer ticks rounded.
    for col,style in [(1,"Sea,very thick"),(2,"Rust,very thick,dashed"),(4,"Sea,very thick")]:
        points=[((32 if col<4 else 275)+166*i/30,39+91*(r[col]/6 if col<4 else (r[col]-17.5)/2))
                for i,r in enumerate(rows)]
        line(points,style)
        dot(*points[15],"Ink")
    label(70,10,"Send","Sea");label(152,10,"Return","Rust")
    label(357,10,r"Emission offset ${d_{\mathrm{echo}}}$","Slate")
    save("echo")




if __name__=="__main__":
    topology()
    echo()
