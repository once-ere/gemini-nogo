# E3. Two spin structures. Maple 2025.
# Which wave patterns survive the spatial identification?
# The batch worksheet sets destination before reading this file. A standalone run writes
# maple.csv.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
# CSV order after example and k: Mode n, Gluing sign, Eigenvalue, Multiplicity, Energy.
emit := proc(ex,k,values)
  global fd;
  fprintf(fd,"%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",ex,k,op(evalf(values)));
end proc:
# E3
# Pair consecutive rows at mode n=floor(k/2), from 0 to 7. The first member uses positive
# gluing and the next uses negative gluing.
# The gluing choice and the parity of n fix the sign of the spatial eigenvalue. Squaring
# that value removes the sign in the energy.
for k from 0 to 15 do
   n := iquo(k,2): sgn := (-1)^k: ell := sgn*(-1)^n*(n+3/2):
   # The two signs have the same absolute eigenvalue n+3/2 and multiplicity (n+1)(n+2).
   emit(3,k,[n,sgn,ell,(n+1)*(n+2),sqrt(ell^2+4)])
end do:
fclose(fd):
printf("%s | 16 cases\n",kernelopts(version)):
