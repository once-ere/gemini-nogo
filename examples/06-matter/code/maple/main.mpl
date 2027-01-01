# E6. Reconstruction from tagged dust. Execute in Maple 2025.
# Can matter labels determine distances in this model?
# The batch worksheet sets destination before reading this file. A standalone run writes
# maple.csv.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
# CSV order after example and k: Fraction u, Count w, Mass m, Radius, Radial scale.
emit := proc(k,values)
  global fd;
  fprintf(fd,"6,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
# Sample the blue fraction u=k/16. Use central length L=1 and profile parameter s=2 on the
# slice of maximum size.
# The tag count fixes the mass profile. The radial scale measures distance per angular
# step and stays finite even where the areal radius stops increasing.
for k from 0 to 16 do
    u := k/16: a := 1+2*u:
    # Use z as a dummy variable so the upper limit u stays fixed during integration.
    mass := int((3+10*z)*sqrt(z)/2,z=0..u):
    # Integrating (3+10u) sqrt(u)/2 from the center yields (1+2u) u^(3/2). Use the regular
    # radial scale at u=1.
    emit(k,[u,u*(3+10*u),mass,2*a*sqrt(u),2*(1+6*u)])
end do:
fclose(fd):
printf("%s | E6 | 17 cases\n",kernelopts(version)):
