# E9. The moving boundary of the trapped spheres. Execute in Maple 2025.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
emit := proc(k,values)
  global fd;
  fprintf(fd,"9,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
for k from 0 to 32 do
    x := k*Pi/64: u := sin(x)^2:
    arrival := (1+2*sin(z)^2)*(Pi-2*z+sin(2*z)):
    slope := eval(diff(arrival,z),z=x):
    radial := 2*u*(3+10*u)+slope:
    emit(k,[x,eval(arrival,z=x),slope,radial,(radial-slope)*(radial+slope)])
end do:
fclose(fd):
printf("%s | E9 | 33 cases\n",kernelopts(version)):
