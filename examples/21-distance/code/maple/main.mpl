# Definitions and notation for example 21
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
# Geometry. A quadrupole describes the directional part of the second moment of
# mass after removing its direction-independent part. Parallel devices have
# aligned axes. d_sep is separation and omega is angular frequency. With light
# speed one, x_sep = omega d_sep is the phase across that separation.
# Projection. Retain the part perpendicular to the wave direction and subtract
# its average diagonal component in that plane. This is the transverse traceless
# projection. For direction cosine mu_dir relative to the separation axis its
# averaged weight is (1 + 6 mu_dir^2 + mu_dir^4)/8.
# Correlation. B_corr is the weighted average of cos(x_sep mu_dir), divided by
# the same integral with cosine replaced by one. The two normalized collective
# responses have eigenvalues 1 + B_corr and 1 - B_corr. Their smaller value is 1
# - abs(B_corr), where abs means absolute value.
# Contrast. Matching means the two changes have the same sign. Opposite means
# reversed signs. Remaining interference fractions are 2^(-2(1 + B_corr)) and
# 2^(-2(1 - B_corr)), respectively. The one least affected depends on the sign
# of the correlation.
# Reading the program. The local x or sep is x_sep. Integration runs over the
# direction cosine mu_dir, usually called u or mu. A local b is B_corr. The
# last result is the smaller response eigenvalue, whereas the two preceding
# results are visibilities.
# CSV means comma-separated values. Read each row as example number, index k and
# five measured or calculated values. The names in the equations above identify
# physical quantities. The source below uses local variable names for
# intermediate calculations.
# E21. How separation spoils a shared phase. Maple 2025.
# Does separation reverse which pair is protected?
# The batch worksheet sets destination before reading this file. A standalone run writes
# maple.csv.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
# CSV order after example and k: Separation, Correlation, Matching, Opposite, Small
# eigenvalue.
emit := proc(k,values)
  global fd;
  fprintf(fd,"21,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
# Use parallel quadrupoles separated along the third axis. Sample separation in phase
# units x_sep=k pi/8 for one narrow band.
# Average the direction-dependent cosine with the projected polarization weight. Normalize
# the result to one at zero distance before computing the two visibilities.
for k from 0 to 32 do
    sep:=k*Pi/8:
    if k=0 then b:=1 else
        b:=evalf(Int(5*(1+6*u^2+u^4)*cos(sep*u)/16,u=0..1),25)
    end if:
    # The even angular polynomial integrates to 16/5 on [0,1]. Its reciprocal normalizes
    # the cosine average to one at zero separation.
    emit(k,[sep,b,2^(-2*(1+b)),2^(-2*(1-b)),1-abs(b)])
end do:
fclose(fd):
printf("%s | E21 | 33 cases\n",kernelopts(version)):
