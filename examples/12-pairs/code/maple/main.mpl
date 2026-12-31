# E12. Two occupied modes and a protected coherence. Maple 2025.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
emit := proc(k,values)
  global fd;
  fprintf(fd,"12,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
for k from 0 to 32 do
    t:=k/32:
    gap:=g->exp(-2*t*g^2):
    emit(k,[t,gap(2),gap(0),gap(1)^2,gap(2)/2])
end do:
fclose(fd):
printf("%s | E12 | 33 cases\n",kernelopts(version)):
