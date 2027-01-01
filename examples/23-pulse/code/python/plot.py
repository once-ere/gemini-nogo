# Definitions and notation for example 23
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
# Pulse and spectrum. T_pulse is the Gaussian width in inverse frequency units.
# Here t is elapsed time in the same units. The controlled force is A_pulse
# exp(-t^2/(2 T_pulse^2)). A_pulse is its peak amplitude. J_spec(omega) =
# omega^5 exp(-omega^2) weights coupling per angular frequency. The exponential
# models the finite spatial extent of the devices.
# Calibration. The source and pointer share a response profile. A two-body phase
# is a wave angle multiplying the product of their two signs. Set it to pi/4 by
# adjusting the peak, assuming no extra direct interaction. Calibration means
# choosing that peak separately for each width. The ratio p_width = T_pulse^2/(1
# + T_pulse^2) runs from zero toward one.
# Displacement and error. d_noise = pi A_pulse^2 T_pulse^2/(1 + T_pulse^2)^3
# measures how much information remains in the final field. A source eigenstate
# has a definite input sign. Its error probability is (1 - exp(-4 d_noise))/2,
# the chance of reading the other sign.
# Energy and scale. The mean radiated energy is 15 sqrt(pi) d_noise divided by 4
# sqrt(1 + T_pulse^2). sqrt is the positive square root. The vertical axis is
# logarithmic, so equal steps multiply values by the same factor. Infinite
# Gaussian tails mean the pulse never stops exactly.
# CSV means comma-separated values. A table row starts with the example number
# and the row index. The drawing maps the calculated columns to positions
# measured in printer points. TikZ is the drawing language used by the TeX
# typesetting program.
"""Draw E23 using its recorded Python values. All coordinates are TeX points."""
import csv
from math import log10
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
# Drop the two integer keys before plotting. The remaining zero-based indices are
# 0 = Width T_pulse, 1 = Amplitude, 2 = Noise d_noise, 3 = Error chance, 4 = Energy.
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


# At k=6 the wrong-label chance is about 2.96 percent. At k=30 it is about 0.00607
# percent, or 61 per million. This assumes perfect calibration and an ideal Gaussian
# with infinite tails.
def pulse():
    start()
    label(167,154,r"\textbf{A slower measurement}")
    axis(46,37,253,98,[(j/4,str(2*j)) for j in range(5)],
         [((j+5)/6,r"$10^{"+str(j)+"}$") for j in (-5,-3,-1,1)])
    for idx,col,c in [(4,"Rust","dashed"),(3,"Sea","solid")]:
        pts=[(46+253*r[0]/8,37+98*(log10(r[idx])+5)/6) for r in rows]
        line(pts,col+",very thick,"+c)
        for a,b in pts[::5]:
            dot(a,b,col,1.8)
    label(170,10,"Pulse width","Slate")
    label(383,127,r"\textbf{Readout error}","Sea")
    label(383,107,"Solid line")
    label(383,76,r"\textbf{Radiated energy}","Rust")
    label(383,56,"Dashed line")
    label(383,25,"Logarithmic axis","Slate")
    save("pulse")


if __name__=="__main__":
    pulse()
