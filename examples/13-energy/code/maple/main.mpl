# E13. A control that violates energy conservation. Maple 2025.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
emit := proc(k,values)
  global fd;
  fprintf(fd,"13,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
for k from 0 to 24 do
    t:=k/16:
    e:=2+exp(-2*y)/4:
    current:=subs(y=t,e):
    emit(k,[t,2,current,subs(y=t,diff(e,y)),9/4-current])
end do:
fclose(fd):
printf("%s | E13 | 25 cases\n",kernelopts(version)):
