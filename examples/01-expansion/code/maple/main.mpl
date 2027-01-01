# E1. Expansion and recollapse. Maple 2025.
# When does the universe stop growing?
# The batch worksheet sets destination before reading this file. A standalone run writes
# maple.csv.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
aa := 3: bb := 4: phi := arctan(aa/bb):
radius := u -> aa*(1-cos(u))+bb*sin(u):
age := u -> aa*(u-sin(u))+bb*(1-cos(u)):
if simplify(D(radius)(u)^2+radius(u)^2-2*aa*radius(u)-bb^2,trig) <> 0 then
   error "Friedmann constraint failed"
end if:
fd := fopen(destination,WRITE,TEXT):
# CSV order after example and k: Conformal time, Size, Slope, Age, Residual.
emit := proc(ex,k,values)
  global fd;
  fprintf(fd,"%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",ex,k,op(evalf(values)));
end proc:
# E1
# A=3 and B=4 set the matter content. Divide the conformal lifetime pi + 2 atan(3/4) into
# 64 steps, including both limiting endpoints.
# The scale factor converts conformal intervals to proper time. Its integral gives the age
# and its derivative changes sign at maximum size.
for k from 0 to 64 do
   t0 := (Pi+2*phi)*k/64:
   rad := radius(t0): vel := D(radius)(t0):
   # Write a = A + 5 sin(eta-phi). At the midpoint the cosine vanishes, so the derivative
   # must be zero.
   emit(1,k,[t0,rad,vel,age(t0),vel^2+rad^2-2*aa*rad-bb^2])
end do:
fclose(fd):
printf("%s | 65 cases\n",kernelopts(version)):
