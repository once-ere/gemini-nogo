# E11. One fermion and a phase scan. Maple 2025.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
emit := proc(k,values)
  global fd;
  fprintf(fd,"11,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
for k from 0 to 40 do
    t:=k/20: v:=exp(-2*t):
    p:=(1+v*cos(2*Pi*t))/2:
    weights:=[(1-v)/2,(1+v)/2]:
    emit(k,[t,v,p,add(j^2,j in weights),weights[1]])
end do:
fclose(fd):
printf("%s | E11 | 41 cases\n",kernelopts(version)):
