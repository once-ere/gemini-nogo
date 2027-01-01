# E8. Both light fronts on a sphere. Execute in Maple 2025.
# When are both future light fronts shrinking?
# The batch worksheet sets destination before reading this file. A standalone run writes
# maple.csv.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
# CSV order after example and k: Phase, Time, Radius, Outward rate, Inward rate.
emit := proc(k,values)
  global fd;
  fprintf(fd,"8,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
# On the shell u=0.96, use L=1 and s=2. The phase is (k-13) asin(0.2)/5, centered on the
# moment of rest.
# The null expansions compare the shell speed with opposite light directions. Classify a
# future trapped sphere only when both rates are negative.
for k from 0 to 26 do
    e := (k-13)*arcsin(1/5)/5: a := sqrt(24/25):
    age := 73*(e+sin(e))/25: radius := 73*a*(1+cos(e))/25:
    vel := -a*tan(e/2):
    # The term 0.2 is sqrt(1-u). It enters the two expansions with opposite signs. At k=23
    # it cancels the inward motion.
    emit(k,[e,age,radius,2*(vel+1/5)/radius,2*(vel-1/5)/radius])
end do:
fclose(fd):
printf("%s | E8 | 27 cases\n",kernelopts(version)):
