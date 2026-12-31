# E22. Short-distance sensitivity. Maple 2025.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
emit := proc(k,values)
  global fd;
  fprintf(fd,"22,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
for k from 0 to 32 do
    y:=k/4: rempart:=-arctan(y):
    raw:=y^5/5-y^3/3+y+rempart:
    sm:=1-(1+y^2+y^4/2)*exp(-y^2):
    emit(k,[y,raw,rempart,y^4/(4*Pi),sm])
end do:
fclose(fd):
printf("%s | E22 | 33 cases\n",kernelopts(version)):
