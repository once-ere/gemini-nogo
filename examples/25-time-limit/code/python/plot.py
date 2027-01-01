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
# Dust and gravity. Dust means freely falling particles with negligible pressure. A
# shell is a spherical layer. Set light speed and central length to one. The fraction
# u_dust labels the shell and is fixed at 24/25. The nonnegative number s_dust changes
# the length profile S = 1 + s_dust u_dust.
# Attraction. The areal radius R gives surface area 4 pi R^2. K_r is radial separation
# acceleration per unit separation. The positive scale b_tide is the magnitude of the
# angular acceleration per unit separation. A positive ratio K_r / b_tide means radial
# stretching at simultaneous rest.
# Trapping. A future trapped sphere has both future light fronts losing area. At the
# trial time t_A the outward front first stops growing during collapse. R then equals
# twice the enclosed gravitational mass in length units. Time t is proper time measured
# from simultaneous rest.
# I1 and the time limit. I1 asks for trapping inside the recovered spacetime. Its
# central worldline ends at t = pi, excluded. Delta_window is pi minus t_A. Only a
# positive value admits this crossing and a later trapped interval for the chosen layer.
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
    XTICKS = [(0,"0"),(0.5,"2"),(1,"4")]
    MARKS = (12,13)
    ABSCISSA = "Profile slope"
    panel(39,"Time left at trial crossing",2,-1,2.5,"Sea")
    panel(274,"Radial tide ratio at rest",4,-1,0.3,"Rust")
    save("window")
