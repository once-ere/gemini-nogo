# E15. Einstein evolution with the trace anomaly. Maple 2025.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
emit := proc(k,values)
  global fd;
  fprintf(fd,"15,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
for k from 0 to 32 do
    b:=1+k/8: alpha:=11/(48000*Pi^2):
    source:=9/(25*y^6)+16/(25*y^4):
    hh:=sqrt(2*source/(1+sqrt(1-4*alpha*source))):
    speed:=subs(y=b,hh): refh:=subs(y=b,sqrt(source)):
    emit(k,[b,speed,subs(y=b,y*hh*diff(hh,y)),refh,10^6*(speed/refh-1)])
end do:
fclose(fd):
printf("%s | E15 | 33 cases\n",kernelopts(version)):
