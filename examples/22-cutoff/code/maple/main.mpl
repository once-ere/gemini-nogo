# E22. Short-distance sensitivity. Maple 2025.
# What changes when we include faster waves?
# The batch worksheet sets destination before reading this file. A standalone run writes
# maple.csv.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
# CSV order after example and k: Cutoff, Raw response, Remainder, Sudden loss, Smooth
# loss.
emit := proc(k,values)
  global fd;
  fprintf(fd,"22,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
# Set cutoff y=k/4, spectral strength 1/pi, Gaussian width one and response frequency one.
# Take the long-duration limit for sudden switching.
# The raw response includes powers five, three and one of the cutoff. Removing those terms
# isolates a finite remainder. Loss of visibility is a separate calculation.
for k from 0 to 32 do
    y:=k/4: rempart:=-arctan(y):
    raw:=y^5/5-y^3/3+y+rempart:
    sm:=1-(1+y^2+y^4/2)*exp(-y^2):
    # The Gaussian exponent is the normalized lower incomplete gamma function at shape 3
    # and argument cutoff squared. It saturates at one.
    emit(k,[y,raw,rempart,y^4/(4*Pi),sm])
end do:
fclose(fd):
printf("%s | E22 | 33 cases\n",kernelopts(version)):
