# E3. Two spin structures. Maple 2025.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
emit := proc(ex,k,values)
  global fd;
  fprintf(fd,"%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",ex,k,op(evalf(values)));
end proc:
# E3
for k from 0 to 15 do
   n := iquo(k,2): sgn := (-1)^k: ell := sgn*(-1)^n*(n+3/2):
   emit(3,k,[n,sgn,ell,(n+1)*(n+2),sqrt(ell^2+4)])
end do:
fclose(fd):
printf("%s | 16 cases\n",kernelopts(version)):
