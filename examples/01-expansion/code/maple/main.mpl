# Definitions and notation for example 1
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
# Dust and radiation. Dust means freely falling matter with negligible pressure.
# Radiation has pressure equal to one third of its energy density. A_dust and
# B_rad are positive lengths fixed by the conserved amount of dust and
# radiation. B_rad squared is proportional to radiation density times the fourth
# power of size.
# Clocks and size. a is the scale factor, the length of one unit on the spatial
# map. A comoving observer stays at fixed map coordinates. Proper time t is that
# observer's clock reading. Conformal time eta obeys dt = a d(eta) when light
# speed is one. A prime on a means derivative with respect to eta.
# Expansion and recollapse. a = A_dust (1 - cos(eta)) + B_rad sin(eta). Positive
# slope means growth. The slope changes from positive to negative at maximum
# size. atan is inverse tangent on the interval from minus pi/2 to pi/2.
# Friedmann constraint. The residual is a'^2 + a^2 - 2 A_dust a - B_rad^2. The
# gravity equation sets it to zero. A small computed value measures rounding
# error. The two a = 0 rows are limiting values, outside the spacetime.
# Reading the program. The constants dustLength and radiationLength (DUST
# and RADIATION in Rust) are A_dust and B_rad. The angle phi equals
# atan(A_dust/B_rad). A size or age function takes conformal time eta. The
# age is proper time t. The slope is the derivative of a with respect to
# eta.
# CSV means comma-separated values. Read each row as example number, index k and
# five measured or calculated values. The names in the equations above identify
# physical quantities. The source below uses local variable names for
# intermediate calculations.
# E1. Expansion and recollapse. Maple 2025.
# When does the universe stop growing?
# The batch worksheet sets destination before reading this file. A standalone run writes
# maple.csv.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
dustLength := 3: radiationLength := 4: phi := arctan(dustLength/radiationLength):
radius := u -> dustLength*(1-cos(u))+radiationLength*sin(u):
age := u -> dustLength*(u-sin(u))+radiationLength*(1-cos(u)):
if simplify(D(radius)(u)^2+radius(u)^2-2*dustLength*radius(u)-radiationLength^2,trig) <> 0 then
   error "Friedmann constraint failed"
end if:
fd := fopen(destination,WRITE,TEXT):
# CSV order after example and k: Conformal time, Size, Slope, Age, Residual.
emit := proc(ex,k,values)
  global fd;
  fprintf(fd,"%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",ex,k,op(evalf(values)));
end proc:
# E1
# A_dust=3 and B_rad=4 set the matter content. Divide the conformal lifetime pi + 2 atan(3/4) into
# 64 steps, including both limiting endpoints.
# The scale factor converts conformal intervals to proper time. Its integral gives the age
# and its derivative changes sign at maximum size.
for k from 0 to 64 do
   t0 := (Pi+2*phi)*k/64:
   rad := radius(t0): vel := D(radius)(t0):
   # Write a = A_dust + 5 sin(eta-atan(3/4)). At the midpoint the cosine vanishes, so the derivative
   # must be zero.
   emit(1,k,[t0,rad,vel,age(t0),vel^2+rad^2-2*dustLength*rad-radiationLength^2])
end do:
fclose(fd):
printf("%s | 65 cases\n",kernelopts(version)):
