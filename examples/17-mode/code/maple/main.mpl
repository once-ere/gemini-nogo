# E17. A tidal oscillator writes a signal. Maple 2025.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
emit := proc(k,values)
  global fd;
  fprintf(fd,"17,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
for k from 0 to 32 do
    t:=k*Pi/16: n:=(1-cos(t))/4:
    vis:=exp(-n):
    emit(k,[t,n,-n,vis,vis*sin((t-sin(t))/4)])
end do:
fclose(fd):
printf("%s | E17 | 33 cases\n",kernelopts(version)):
