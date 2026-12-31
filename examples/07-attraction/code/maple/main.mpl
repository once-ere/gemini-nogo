# E7. Attraction and radial stretching. Execute in Maple 2025.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
emit := proc(k,values)
  global fd;
  fprintf(fd,"7,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
for k from 0 to 16 do
    u := k/16: b := 1/(8*(1+2*u)^2):
    dens := b*(3+10*u)/(1+6*u): tide := 2*b-dens:
    if simplify(tide-2*b+dens) <> 0 then error "trace" end if:
    emit(k,[u,-b,tide,dens,48*(b-dens/3)^2])
end do:
fclose(fd):
printf("%s | E7 | 17 cases\n",kernelopts(version)):
