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
# Use elapsed time x=k/10 in inverse cutoff units. Set the force difference to one and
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
