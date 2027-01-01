# E23. An increasingly accurate continuum detector. Maple 2025.
# Can slower pulses reduce both errors and radiation?
# The batch worksheet sets destination before reading this file. A standalone run writes
# maple.csv.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
# CSV order after example and k: Width T, Amplitude, Noise d, Error chance, Energy.
emit := proc(k,values)
  global fd;
  fprintf(fd,"23,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
# Set width T=0.5+k/4. Use coincident detector profiles, a Gaussian envelope, unit
# spectral strength and zero residual direct phase.
# Adjust the amplitude at each width to keep the two-body angle at pi/4. The remaining
# field displacement sets both the readout error and radiated energy.
for k from 0 to 30 do
    t:=1/2+k/4: p:=t^2/(1+t^2):
    amp:=1/sqrt(t*p*(8*p^2-20*p+15)):
    d:=Pi*amp^2*t^2/(1+t^2)^3:
    # Writing p = T^2/(1+T^2) keeps the phase polynomial bounded. Fix the phase before
    # evaluating the error, otherwise weaker readings can look cheaper.
    emit(k,[t,amp,d,(1-exp(-4*d))/2,15*sqrt(Pi)*d/(4*sqrt(1+t^2))])
end do:
fclose(fd):
printf("%s | E23 | 31 cases\n",kernelopts(version)):
