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
# Step through inverse scale z=1-k/32 with clock parameter 0.6. Repeat the integral for
# radiation strengths 0.16, 0.64 and 2.56.
# Integrate from z to one so the infinite future becomes a regular endpoint at zero.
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
