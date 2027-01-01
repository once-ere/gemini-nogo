# E5. Lattice doubling and the Wilson term. Maple 2025.
# Why does a lattice give extra zero modes?
# The batch worksheet sets destination before reading this file. A standalone run writes
# maple.csv.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
# CSV order after example and k: Count h, Orientation, Kinetic norm, Wilson mass, Squared
# norm.
emit := proc(ex,k,values)
  global fd;
  fprintf(fd,"%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",ex,k,op(evalf(values)));
end proc:
# E5
# Read k as four binary digits. Each zero selects angle 0 and each one selects pi in a
# flat Euclidean momentum direction.
# The sine vanishes at both ends of each direction. The Wilson term adds two units of mass
# for each pi component, lifting every corner except the origin.
for k from 0 to 15 do
   h := add(irem(iquo(k,2^j),2),j=0..3):
   # The number of set bits gives the Wilson mass divided by two. Flipping a bit reverses
   # the orientation.
   emit(5,k,[h,(-1)^h,0,2*h,4*h^2])
end do:
fclose(fd):
printf("%s | 16 cases\n",kernelopts(version)):
