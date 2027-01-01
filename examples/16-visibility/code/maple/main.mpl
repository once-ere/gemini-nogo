# Definitions and notation for example 16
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
# Scale and time. a is size relative to the start. z_inv = 1/a is the inverse
# scale. The plotted horizontal coordinate is 1 - z_inv. A scalar clock is a
# physical field whose value labels time. Its reading changes more slowly per
# unit proper time as the universe expands.
# Expansion law. s_clock controls the clock energy, r_rad gives radiation
# strength and alpha_trace weights the quantum correction to the stress tensor
# trace. The dimensionless expansion rate h_rate is the smaller positive
# solution of h_rate^2 = s_clock^2/a^6 + r_rad/a^4 + alpha_trace h_rate^4.
# Elapsed clock reading. u_clock is the integral of s_clock/(a^4 h_rate) from
# size one to the final size. Equivalently integrate s_clock z_inv^2/h_rate from
# the final inverse scale to one. For positive radiation the latter integrand
# tends to s_clock/sqrt(r_rad) at zero. This limit explains why the reading can
# stay finite.
# Visibility. V = exp(-gamma_loss u_clock) is the remaining fraction of
# interference contrast. gamma_loss is the rate of phase loss. The three columns
# use different radiation strengths. Infinite proper time is represented only by
# a limiting row.
# Reading the program. The input z is z_inv and r is r_rad. The integration
# variable is inverse scale. In C, x and w store the numerical integration
# nodes and weights. A result called t or time is u_clock for r_rad = 0.64. It
# is a scalar reading, distinct from proper time.
# CSV means comma-separated values. Read each row as example number, index k and
# five measured or calculated values. The names in the equations above identify
# physical quantities. The source below uses local variable names for
# intermediate calculations.
# E16. Residual visibility at late times. Maple 2025.
# How much interference survives unlimited expansion?
# The batch worksheet sets destination before reading this file. A standalone run writes
# maple.csv.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
# CSV order after example and k: Inverse scale, Clock interval, Low radiation, Central
# case, High radiation.
emit := proc(k,values)
  global fd;
  fprintf(fd,"16,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
# Step through inverse scale z_inv=1-k/32 with clock parameter 0.6. Repeat the integral for
# radiation strengths 0.16, 0.64 and 2.56.
# Integrate from z_inv to one so the infinite future becomes a regular endpoint at zero.
# Exponentiating minus twice the clock interval gives the remaining contrast.
for k from 0 to 32 do
    z:=1-k/32:
    elapsed:=proc(r,lo)
        local y,u,weight;
        if lo=1 then return 0 end if;
        u:=r+9*y^2/25;
        weight:=(3/5)*sqrt((1+sqrt(1-11*y^4*u/(12000*Pi^2)))/(2*u));
        return evalf(Int(weight,y=lo..1),21)
    end proc:
    t:=elapsed(16/25,z):
    # Factoring out the fourth power of inverse scale prevents a spurious zero divided by
    # zero in the late-time integrand.
    emit(k,[z,t,exp(-2*elapsed(4/25,z)),exp(-2*t),exp(-2*elapsed(64/25,z))])
end do:
fclose(fd):
printf("%s | E16 | 33 cases\n",kernelopts(version)):
