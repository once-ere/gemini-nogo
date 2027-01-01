# E15. Einstein evolution with the trace anomaly. Maple 2025.
# How large is the trace anomaly correction?
# The batch worksheet sets destination before reading this file. A standalone run writes
# maple.csv.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
# CSV order after example and k: Scale a, Rate H, Derivative, Classical rate, Increase.
emit := proc(k,values)
  global fd;
  fprintf(fd,"15,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
# Take scale a=1+k/8. The clock contributes 0.36/a^6 and radiation contributes 0.64/a^4.
# Set alpha=11/(48000 pi^2).
# Choose the solution that approaches the classical rate when alpha tends to zero. The
# small relative correction is easier to read in parts per million.
for k from 0 to 32 do
    b:=1+k/8: alpha:=11/(48000*Pi^2):
    source:=9/(25*y^6)+16/(25*y^4):
    hh:=sqrt(2*source/(1+sqrt(1-4*alpha*source))):
    speed:=subs(y=b,hh): refh:=subs(y=b,sqrt(source)):
    # For x = H squared, solve x = d + alpha*x*x on the branch near d. Differentiate
    # before converting the small relative shift to ppm.
    emit(k,[b,speed,subs(y=b,y*hh*diff(hh,y)),refh,10^6*(speed/refh-1)])
end do:
fclose(fd):
printf("%s | E15 | 33 cases\n",kernelopts(version)):
