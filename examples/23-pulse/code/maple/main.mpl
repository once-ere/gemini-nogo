# E23. An increasingly accurate continuum detector. Maple 2025.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
emit := proc(k,values)
  global fd;
  fprintf(fd,"23,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
for k from 0 to 30 do
    t:=1/2+k/4: p:=t^2/(1+t^2):
    amp:=1/sqrt(t*p*(8*p^2-20*p+15)):
    d:=Pi*amp^2*t^2/(1+t^2)^3:
    emit(k,[t,amp,d,(1-exp(-4*d))/2,15*sqrt(Pi)*d/(4*sqrt(1+t^2))])
end do:
fclose(fd):
printf("%s | E23 | 31 cases\n",kernelopts(version)):
