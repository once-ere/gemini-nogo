# E4. Spinor evolution over one circuit. Maple 2025.
# How much of the spinor moves into its second component?
# The batch worksheet sets destination before reading this file. A standalone run writes
# maple.csv.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
# CSV order after example and k: Energy, Real U11, Imaginary U11, Imaginary U21, Transfer.
emit := proc(ex,k,values)
  global fd;
  fprintf(fd,"%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",ex,k,op(evalf(values)));
end proc:
# E4
# Each group of eight rows scans n=0 through 7. The groups use (mass, sign) equal to
# (0,+1), (0,-1), (2,+1) and (2,-1).
# Evolve the first basis vector for pi conformal units. Squaring the magnitude of the
# lower amplitude gives the transfer weight.
for k from 0 to 31 do
   n := irem(k,8): mu := 2*iquo(k,16):
   ell := (-1)^(n+iquo(k,8))*(n+3/2): en := sqrt(mu^2+ell^2):
   diag := cos(Pi*en): fac := -sin(Pi*en)/en:
   if simplify(diag^2+(ell^2+mu^2)*fac^2,trig) <> 1 then error "unitarity" end if:
   # The Hamiltonian squares to energy squared times identity. This gives a sine term
   # divided by energy in the off-diagonal amplitude.
   emit(4,k,[en,diag,mu*fac,ell*fac,(ell*fac)^2])
end do:
fclose(fd):
printf("%s | 32 cases\n",kernelopts(version)):
