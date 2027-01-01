# E14. A quantum source for the expansion. Maple 2025.
# Which part of the distribution sources expansion?
# The batch worksheet sets destination before reading this file. A standalone run writes
# maple.csv.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
# CSV order after example and k: Momentum, Warmer, Cooler, Radiation, Coherence.
emit := proc(k,values)
  global fd;
  fprintf(fd,"14,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
# Sample dimensionless momentum x=k/4. Compare two fermion populations whose temperatures
# differ by a factor of two.
# The energy density uses the sum of occupations weighted by momentum cubed. Coherence
# uses their difference, so the two observables need separate columns.
for k from 0 to 48 do
    x:=k/4:
    hot:=1/(1+exp(x)): cool:=1/(1+exp(2*x)):
    temp4:=(16/25)*60*100/(7*Pi^2*(1+1/16)):
    # The cooler distribution has half the temperature. Its integrated radiation scales as
    # (1/2)^4, explaining the 1/16 normalization.
    emit(k,[x,hot,cool,temp4*x^3*(hot+cool)/(50*Pi^2),(hot-cool)/4])
end do:
fclose(fd):
printf("%s | E14 | 49 cases\n",kernelopts(version)):
