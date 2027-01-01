# E7. Attraction and radial stretching. Execute in Maple 2025.
# Can matter stretch radially while its volume shrinks?
# The batch worksheet sets destination before reading this file. A standalone run writes
# maple.csv.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
# CSV order after example and k: Fraction u, Angular tide, Radial tide, Scaled density,
# Weyl square.
emit := proc(k,values)
  global fd;
  fprintf(fd,"7,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
# Use the maximum-size slice with L=1, s=2 and blue fraction u=k/16. Measure the response
# per unit separation.
# The two angular directions have equal negative tides. Their sum with the radial tide
# must equal minus the scaled density.
for k from 0 to 16 do
    u := k/16: b := 1/(8*(1+2*u)^2):
    dens := b*(3+10*u)/(1+6*u): tide := 2*b-dens:
    if simplify(tide-2*b+dens) <> 0 then error "trace" end if:
    # The radial numerator is proportional to 2u-1, so the sign changes halfway along this
    # grid.
    emit(k,[u,-b,tide,dens,48*(b-dens/3)^2])
end do:
fclose(fd):
printf("%s | E7 | 17 cases\n",kernelopts(version)):
