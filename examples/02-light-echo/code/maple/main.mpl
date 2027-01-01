# E2. The returning light pulse. Maple 2025.
# Can a returning light pulse change color?
# The batch worksheet sets destination before reading this file. A standalone run writes
# maple.csv.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
aa := 3: bb := 4: phi := arctan(aa/bb):
radius := u -> aa*(1-cos(u))+bb*sin(u):
age := u -> aa*(u-sin(u))+bb*(1-cos(u)):
fd := fopen(destination,WRITE,TEXT):
# CSV order after example and k: Offset, Launch size, Return size, Redshift, Delay.
emit := proc(ex,k,values)
  global fd;
  fprintf(fd,"%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",ex,k,op(evalf(values)));
end proc:
# E2
# Use A=3, B=4 and phi=atan(3/4). Launch at (k+1) phi/16 and receive pi conformal time
# units later.
# A ray returns to the same spatial point at a later event. The size ratio sets its
# redshift while the difference of integrated ages gives the delay.
for k from 0 to 30 do
   te := phi*(k+1)/16: tr := te+Pi:
   # The phase shift pi reverses the sine about the mean radius 3. The two sizes must add
   # to 6.
   emit(2,k,[te-phi,radius(te),radius(tr),radius(tr)/radius(te)-1,age(tr)-age(te)])
end do:
fclose(fd):
printf("%s | 31 cases\n",kernelopts(version)):
