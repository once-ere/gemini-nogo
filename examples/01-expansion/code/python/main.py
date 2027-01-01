"""E1. Expansion and recollapse. Emits 65 CSV rows."""
# When does the universe stop growing?
from math import atan2, cos, sin, pi

A, B = 3., 4.
phi = atan2(A, B)
end = pi + 2*phi


# A=3 and B=4 set the matter content. Divide the conformal lifetime pi + 2 atan(3/4) into
# 64 steps, including both limiting endpoints.
def scale(t):
    return 2*A*sin(t/2)**2 + B*sin(t)


# The scale factor converts conformal intervals to proper time. Its integral gives the age
# and its derivative changes sign at maximum size.
def proper(t):
    return A*(t-sin(t)) + B*(1-cos(t))


def history():
    for k in range(65):
        t = end*k/64
        a = scale(t)
        p = A*sin(t)+B*cos(t)
        # Write a = A + 5 sin(eta-phi). At the midpoint the cosine vanishes, so the
        # derivative must be zero.
        yield 1, k, t, a, p, proper(t), p*p+a*a-2*A*a-B*B


# CSV order after example and k: Conformal time, Size, Slope, Age, Residual.
if __name__ == "__main__":
    for e, k, *values in history():
        print(e, k, *(format(v, ".16g") for v in values), sep=",")
