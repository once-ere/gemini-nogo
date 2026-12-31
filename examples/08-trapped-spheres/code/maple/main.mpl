# E8. Both light fronts on a sphere. Execute in Maple 2025.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
emit := proc(k,values)
  global fd;
  fprintf(fd,"8,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
for k from 0 to 26 do
    e := (k-13)*arcsin(1/5)/5: a := sqrt(24/25):
    age := 73*(e+sin(e))/25: radius := 73*a*(1+cos(e))/25:
    vel := -a*tan(e/2):
    emit(k,[e,age,radius,2*(vel+1/5)/radius,2*(vel-1/5)/radius])
end do:
fclose(fd):
printf("%s | E8 | 27 cases\n",kernelopts(version)):
