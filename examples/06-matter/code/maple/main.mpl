# E6. Reconstruction from tagged dust. Execute in Maple 2025.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
emit := proc(k,values)
  global fd;
  fprintf(fd,"6,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
for k from 0 to 16 do
    u := k/16: a := 1+2*u:
    mass := int((3+10*z)*sqrt(z)/2,z=0..u):
    emit(k,[u,u*(3+10*u),mass,2*a*sqrt(u),2*(1+6*u)])
end do:
fclose(fd):
printf("%s | E6 | 17 cases\n",kernelopts(version)):
