# E4. Spinor evolution over one circuit. Maple 2025.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
emit := proc(ex,k,values)
  global fd;
  fprintf(fd,"%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",ex,k,op(evalf(values)));
end proc:
# E4
for k from 0 to 31 do
   n := irem(k,8): mu := 2*iquo(k,16):
   ell := (-1)^(n+iquo(k,8))*(n+3/2): en := sqrt(mu^2+ell^2):
   diag := cos(Pi*en): fac := -sin(Pi*en)/en:
   if simplify(diag^2+(ell^2+mu^2)*fac^2,trig) <> 1 then error "unitarity" end if:
   emit(4,k,[en,diag,mu*fac,ell*fac,(ell*fac)^2])
end do:
fclose(fd):
printf("%s | 32 cases\n",kernelopts(version)):
