"""E9. The moving boundary of the trapped spheres. L=1 and s=2. Emit 33 CSV rows."""
# Which points lie on the physical trapping boundary?
from math import pi, sin


# Set L=1 and s=2. Sample material angles x=k pi/64. Apply the open time window 0 < time <
# pi before interpreting the metric.
def sample(k):
    # Differentiate the crossing time with respect to shell angle. Compare its squared
    # slope with the squared radial scale to determine the causal character.
    x = k*pi/64
    u = sin(x)**2
    f = pi-2*x+sin(2*x)
    scale = 1+2*u
    slope = 2*sin(2*x)*f-4*scale*u
    radial = 2*u*(1+6*u)+2*sin(2*x)*f
    # Keep the formal crossings in the CSV so the domain cut is visible. Only k=27 through 31
    # have 0 < time < pi away from the limiting endpoints.
    return x, scale*f, slope, radial, radial**2-slope**2


# CSV order after example and k: Angle x, Time, Slope, Radial scale, Difference.
if __name__ == "__main__":
    for k in range(33):
        print(9, k, *(format(x, ".16g") for x in sample(k)), sep=",")
