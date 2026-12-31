# E16. Residual visibility at late times. Maple 2025.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
emit := proc(k,values)
  global fd;
  fprintf(fd,"16,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
for k from 0 to 32 do
    z:=1-k/32:
    elapsed:=proc(r,lo)
        local y,u,weight;
        if lo=1 then return 0 end if;
        u:=r+9*y^2/25;
        weight:=(3/5)*sqrt((1+sqrt(1-11*y^4*u/(12000*Pi^2)))/(2*u));
        return evalf(Int(weight,y=lo..1),21)
    end proc:
    t:=elapsed(16/25,z):
    emit(k,[z,t,exp(-2*elapsed(4/25,z)),exp(-2*t),exp(-2*elapsed(64/25,z))])
end do:
fclose(fd):
printf("%s | E16 | 33 cases\n",kernelopts(version)):
