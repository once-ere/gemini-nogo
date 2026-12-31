# E1. Expansion and recollapse. Maple 2025.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
aa := 3: bb := 4: phi := arctan(aa/bb):
radius := u -> aa*(1-cos(u))+bb*sin(u):
age := u -> aa*(u-sin(u))+bb*(1-cos(u)):
if simplify(D(radius)(u)^2+radius(u)^2-2*aa*radius(u)-bb^2,trig) <> 0 then
   error "Friedmann constraint failed"
end if:
fd := fopen(destination,WRITE,TEXT):
emit := proc(ex,k,values)
  global fd;
  fprintf(fd,"%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",ex,k,op(evalf(values)));
end proc:
# E1
for k from 0 to 64 do
   t0 := (Pi+2*phi)*k/64:
   rad := radius(t0): vel := D(radius)(t0):
   emit(1,k,[t0,rad,vel,age(t0),vel^2+rad^2-2*aa*rad-bb^2])
end do:
fclose(fd):
printf("%s | 65 cases\n",kernelopts(version)):
