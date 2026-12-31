# E5. Lattice doubling and the Wilson term. Maple 2025.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
emit := proc(ex,k,values)
  global fd;
  fprintf(fd,"%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",ex,k,op(evalf(values)));
end proc:
# E5
for k from 0 to 15 do
   h := add(irem(iquo(k,2^j),2),j=0..3):
   emit(5,k,[h,(-1)^h,0,2*h,4*h^2])
end do:
fclose(fd):
printf("%s | 16 cases\n",kernelopts(version)):
