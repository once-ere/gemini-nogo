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
# Reading the program. The constants dustLength and radiationLength (DUST
# and RADIATION in Rust) are A_dust and B_rad. The size function takes
# conformal time. Python uses eta_e and eta_r for the two times. Rust uses
# a_launch and a_return for the sizes. Only the size ratio gives one plus
# the redshift.
# CSV means comma-separated values. Read each row as example number, index k and
# five measured or calculated values. The names in the equations above identify
# physical quantities. The source below uses local variable names for
# intermediate calculations.
# E2. The returning light pulse. Maple 2025.
# Can a returning light pulse change color?
# The batch worksheet sets destination before reading this file. A standalone run writes
# maple.csv.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
dustLength := 3: radiationLength := 4: phi := arctan(dustLength/radiationLength):
radius := u -> dustLength*(1-cos(u))+radiationLength*sin(u):
age := u -> dustLength*(u-sin(u))+radiationLength*(1-cos(u)):
fd := fopen(destination,WRITE,TEXT):
# CSV order after example and k: Offset, Launch size, Return size, Redshift, Delay.
emit := proc(ex,k,values)
  global fd;
  fprintf(fd,"%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",ex,k,op(evalf(values)));
end proc:
# E2
# Use A_dust=3, B_rad=4 and phi_echo=atan(3/4). Launch at (k+1) phi_echo/16 and receive pi conformal time
# units later.
# A ray returns to the same spatial point at a later event. The size ratio sets its
# redshift while the difference of integrated ages gives the delay.
for k from 0 to 30 do
   te := phi*(k+1)/16: tr := te+Pi:
   # The phase shift pi reverses the sine about the mean radius 3. The two sizes must add
   # to 6.
   emit(2,k,[te-phi,radius(te),radius(tr),radius(tr)/radius(te)-1,age(tr)-age(te)])
end do:
fclose(fd):
printf("%s | 31 cases\n",kernelopts(version)):
