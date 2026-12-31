# E19. Coherence can return. Maple 2025.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
emit := proc(k,values)
  global fd;
  fprintf(fd,"19,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
for k from 0 to 40 do
    t:=k/10:
    fn:=ln(2)*(1-(1-6*x^2+x^4)/(1+x^2)^4):
    chi:=subs(x=t,fn):
    emit(k,[t,chi,exp(-chi),subs(x=t,diff(fn,x)),2^(-t)])
end do:
fclose(fd):
printf("%s | E19 | 41 cases\n",kernelopts(version)):
