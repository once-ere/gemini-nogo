# E10. Wilson term on an actual radial edge. Execute in Maple 2025.
# Does a Wilson link preserve ordinary chirality?
# The batch worksheet sets destination before reading this file. A standalone run writes
# maple.csv.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
# CSV order after example and k: Angle x, Coefficient r, Distance d, Link norm, Chiral
# defect.
emit := proc(k,values)
  global fd;
  fprintf(fd,"10,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
# Pair rows at the same angle x=(floor(k/2)+1) pi/64. Even k turns the Wilson term off and
# odd k turns it on.
# Integrate the radial scale along the edge. The kinetic part anticommutes with the
# chirality matrix while the Wilson part contributes a defect of 2r/d.
for k from 0 to 31 do
    x := (iquo(k,2)+1)*Pi/64: r := irem(k,2):
    d := int(2*(1+6*sin(z)^2),z=0..x):
    mat := Matrix(4,4,(i,j)->piecewise(i=j,-r,abs(i-j)=2,1,0))/(2*d):
    chir := LinearAlgebra:-DiagonalMatrix([1,1,-1,-1]):
    anti := chir . mat + mat . chir:
    blockSize := proc(M) local ii,jj; sqrt(add(add(M[ii,jj]^2,jj=1..4),ii=1..4)) end proc:
    # A matrix entry contributes its squared magnitude to the Frobenius norm. Pair the
    # same distance at r=0 and r=1 to isolate the Wilson effect.
    emit(k,[x,r,d,blockSize(mat),blockSize(anti)])
end do:
fclose(fd):
printf("%s | E10 | 32 cases\n",kernelopts(version)):
