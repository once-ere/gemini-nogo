# Definitions and notation for example 19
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
# Continuum and spectrum. A continuum has a continuous range of angular
# frequencies omega. The spectral density J_spec weights the squared coupling
# per frequency interval. In cutoff units it is (ln(2)/6) omega^5 exp(-omega).
# The cutoff sets the scale above which the exponential suppresses faster modes.
# Loss exponent. x_time is time times the cutoff frequency. For a difference of
# one between the two forces, chi_loss = ln(2) times [1 - Re((1 - i
# x_time)^(-4))]. Here i^2 = -1 and Re takes the real part of a complex number.
# ln is the natural logarithm.
# Visibility. V = exp(-chi_loss) is interference contrast divided by its initial
# value. Its rate of change equals minus V times the slope of chi_loss. A
# negative slope raises contrast while a nonnegative exponent keeps contrast at
# most one.
# Memory. Earlier forces affect later motion of the same field modes. Partial
# recovery of contrast can occur as their phases realign. The comparison model
# forgets a fixed fraction in each equal time step and gives 2^(-x_time).
# Reading the program. The input t is x_time. Python chi and C a give
# chi_loss. The rate column is the derivative of chi_loss with respect to
# x_time. To get the slope of visibility multiply that column by minus the
# current visibility.
# CSV means comma-separated values. Read each row as example number, index k and
# five measured or calculated values. The names in the equations above identify
# physical quantities. The source below uses local variable names for
# intermediate calculations.
# E19. Coherence can return. Maple 2025.
# Can an interference pattern partly return?
# The batch worksheet sets destination before reading this file. A standalone run writes
# maple.csv.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
# CSV order after example and k: Time, Exponent, Visibility, Slope, Constant rate.
emit := proc(k,values)
  global fd;
  fprintf(fd,"19,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
# Use elapsed time x_time=k/10 in inverse cutoff units. Set the force difference to one and
# normalize the late contrast to one half.
# The field spectrum fixes a time-dependent loss exponent. A negative slope of this
# exponent lets the contrast rise even when the spectrum is positive.
for k from 0 to 40 do
    t:=k/10:
    fn:=ln(2)*(1-(1-6*x^2+x^4)/(1+x^2)^4):
    chi:=subs(x=t,fn):
    # The fourth power comes from integrating frequency cubed with an exponential cutoff.
    # Differentiation brings in the fifth power.
    emit(k,[t,chi,exp(-chi),subs(x=t,diff(fn,x)),2^(-t)])
end do:
fclose(fd):
printf("%s | E19 | 41 cases\n",kernelopts(version)):
