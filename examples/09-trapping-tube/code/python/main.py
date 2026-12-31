"""E9. The moving boundary of the trapped spheres. L=1 and s=2. Emit 33 CSV rows."""
from math import pi, sin


def sample(k):
    x = k*pi/64
    u = sin(x)**2
    f = pi-2*x+sin(2*x)
    scale = 1+2*u
    slope = 2*sin(2*x)*f-4*scale*u
    radial = 2*u*(1+6*u)+2*sin(2*x)*f
    return x, scale*f, slope, radial, radial**2-slope**2


if __name__ == "__main__":
    for k in range(33):
        print(9, k, *(format(x, ".16g") for x in sample(k)), sep=",")
