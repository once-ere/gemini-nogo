# Definitions and notation
# Notation and units. k counts rows from zero. An underscore attaches a subscript. The
# entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises
# to a power and sqrt takes the nonnegative square root. An equal sign states equality.
# A minus sign reverses a sign or subtracts. A unit is the reference used to measure a
# quantity.
# Angles and rates. pi is the ratio of circumference to diameter. A radian is an angle
# subtending one radius of arc. cos and sin give horizontal and vertical coordinates on
# a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral
# adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp.
# Angles use radians. The inverse tangent atan and inverse sine asin give the principal
# angles. A subscript plus or minus selects the named alternative.
# Dust and labels. Dust means freely falling particles with negligible pressure. The
# composition fraction u_dust labels a layer. Its value is 1/2 at the test layer.
# Counted rest mass per angular step in gravitational units is w_dust = 3 u_dust. Set
# light speed and central length to one. Time and length then share a unit.
# Turn time. A layer turns when it stops expanding. B_turn is the signed time of the
# outermost turn relative to the center. Each layer turns at t = B_turn u_dust, where t
# is proper time from the central turn. The angle eta_shell measures progress around the
# expansion and collapse cycle. Zero is the turn.
# Measured geometry. R is the radius inferred from surface area 4 pi R^2. Its time
# derivative is positive on expansion. X_rad converts a small change in the material
# angle into a proper radial distance at a fixed time. A positive X_rad keeps
# neighboring layers ordered.
# I1 and the comparison. I1 asks whether matter alone fixes free fall under fixed laws.
# Synchronous rest means all layers turn together. Only the middle row obeys that law.
# Other rows deliberately drop it while keeping the same particle counts and binding
# law.
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
# The two keys identify the example and row. The graph uses the five physical fields.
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



def panel(left, title, column, low, high, color):
    """Plot one column in its own units. The horizontal coordinate follows the input grid."""
    label(left+90,151,r"\textbf{"+title+"}")
    height = 94
    width = 174
    bottom = 39
    def place(y):
        return bottom + height*(y-low)/(high-low)
    ticks = [(0, str(low)), (1, str(high))]
    # The dark horizontal line marks zero. Color is never needed to infer the sign.
    if low < 0 < high:
        ticks.insert(1,(-low/(high-low),"0"))
    axis(left,bottom,width,height,XTICKS,ticks)
    if low < 0 < high:
        line([(left,place(0)),(left+width,place(0))],"Slate,dashed")
    points = [(left + width*k/(len(rows)-1), place(row[column])) for k,row in enumerate(rows)]
    line(points, color+",very thick")
    for index in MARKS:
        dot(*points[index],color,2.35)
    label(left+width/2,10,ABSCISSA,"Slate")


if __name__ == "__main__":
    start()
    XTICKS = [(0,"-0.125"),(0.5,"0"),(1,"0.125")]
    MARKS = (0,8,16)
    ABSCISSA = "Shell phase in radians"
    panel(41,"Signed radial speed",3,-0.05,0.05,"Sea")
    panel(275,"Radial distance per radian",4,1.95,2,"Rust")
    save("turns")
