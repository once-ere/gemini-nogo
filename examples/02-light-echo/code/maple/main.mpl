# E2. The returning light pulse. Maple 2025.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
aa := 3: bb := 4: phi := arctan(aa/bb):
radius := u -> aa*(1-cos(u))+bb*sin(u):
age := u -> aa*(u-sin(u))+bb*(1-cos(u)):
fd := fopen(destination,WRITE,TEXT):
emit := proc(ex,k,values)
  global fd;
  fprintf(fd,"%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",ex,k,op(evalf(values)));
end proc:
# E2
for k from 0 to 30 do
   te := phi*(k+1)/16: tr := te+Pi:
   emit(2,k,[te-phi,radius(te),radius(tr),radius(tr)/radius(te)-1,age(tr)-age(te)])
end do:
fclose(fd):
printf("%s | 31 cases\n",kernelopts(version)):
