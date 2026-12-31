# E18. Reading and disturbing a source. Maple 2025.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
emit := proc(k,values)
  global fd;
  fprintf(fd,"18,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
for k from 0 to 32 do
    g:=k/128: m:=sin(2*Pi*g): pos:=(5+3*m)/10:
    emit(k,[g,m,pos,(3+5*m)/(5+3*m),4*cos(2*Pi*g)/5])
end do:
fclose(fd):
printf("%s | E18 | 33 cases\n",kernelopts(version)):
