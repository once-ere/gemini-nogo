# Definitions and notation for example 5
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
# Grid and momenta. A lattice is a regular grid. Here four Euclidean directions
# have positive squared lengths. Momentum angles u_grid run around a circle in
# each direction. A binary digit of k selects 0 or pi. The count h_corner is the
# number of pi choices.
# Kinetic term. A centered difference estimates a derivative from its two
# neighbors. On a wave it supplies a factor proportional to sin(u_grid). The
# table calls the sum of the four squared sines the kinetic norm. It is a
# squared length. It vanishes at all 16 corners.
# Zeros and doubling. A zero mode is a nonzero wave on which the massless
# operator gives zero. Extra low-energy patterns near distinct zeros are called
# doublers. The orientation (-1)^h_corner is the sign of the product of the four
# slopes of sine. Its sign tells whether the number of reversed directions is
# odd or even.
# Wilson term. W_Wilson is a momentum-dependent mass, the sum of 1 -
# cos(u_grid). At a corner W_Wilson = 2 h_corner. For Dirac matrix D_grid,
# D_grid dagger times D_grid equals the kinetic column plus W_Wilson^2, with the
# sum multiplying the identity matrix. Dagger means transpose and complex
# conjugation. Only the origin keeps zero mass.
# Reading the program. Each bit of k selects zero or pi for one u_grid. A
# local h counts the pi entries and w is W_Wilson. A variable called kin or
# kinetic is a sum of squared sines. The orientation uses the product of
# cosines, including their signs.
# CSV means comma-separated values. Read each row as example number, index k and
# five measured or calculated values. The names in the equations above identify
# physical quantities. The source below uses local variable names for
# intermediate calculations.
# E5. Lattice doubling and the Wilson term. Maple 2025.
# Why does a lattice give extra zero modes?
# The batch worksheet sets destination before reading this file. A standalone run writes
# maple.csv.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
# CSV order after example and k: Count h_corner, Orientation, Kinetic norm, Wilson mass, Squared
# norm.
emit := proc(ex,k,values)
  global fd;
  fprintf(fd,"%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",ex,k,op(evalf(values)));
end proc:
# E5
# Read k as four binary digits. Each zero selects angle 0 and each one selects pi in a
# flat Euclidean momentum direction.
# The sine vanishes at both ends of each direction. The Wilson term adds two units of mass
# for each pi component, lifting every corner except the origin.
for k from 0 to 15 do
   h := add(irem(iquo(k,2^j),2),j=0..3):
   # The number of set bits gives the Wilson mass divided by two. Flipping a bit reverses
   # the orientation.
   emit(5,k,[h,(-1)^h,0,2*h,4*h^2])
end do:
fclose(fd):
printf("%s | 16 cases\n",kernelopts(version)):
