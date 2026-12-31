# E21. How separation spoils a shared phase. Maple 2025.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
emit := proc(k,values)
  global fd;
  fprintf(fd,"21,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
for k from 0 to 32 do
    sep:=k*Pi/8:
    if k=0 then b:=1 else
        b:=evalf(Int(5*(1+6*u^2+u^4)*cos(sep*u)/16,u=0..1),25)
    end if:
    emit(k,[sep,b,2^(-2*(1+b)),2^(-2*(1-b)),1-abs(b)])
end do:
fclose(fd):
printf("%s | E21 | 33 cases\n",kernelopts(version)):
