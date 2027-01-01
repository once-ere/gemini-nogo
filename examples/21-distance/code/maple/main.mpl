# E21. How separation spoils a shared phase. Maple 2025.
# Does separation reverse which pair is protected?
# The batch worksheet sets destination before reading this file. A standalone run writes
# maple.csv.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
# CSV order after example and k: Separation, Correlation, Matching, Opposite, Small
# eigenvalue.
emit := proc(k,values)
  global fd;
  fprintf(fd,"21,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
# Use parallel quadrupoles separated along the third axis. Sample separation in phase
# units x=k pi/8 for one narrow band.
# Average the direction-dependent cosine with the projected polarization weight. Normalize
# the result to one at zero distance before computing the two visibilities.
for k from 0 to 32 do
    sep:=k*Pi/8:
    if k=0 then b:=1 else
        b:=evalf(Int(5*(1+6*u^2+u^4)*cos(sep*u)/16,u=0..1),25)
    end if:
    # The even angular polynomial integrates to 16/5 on [0,1]. Its reciprocal normalizes
    # the cosine average to one at zero separation.
    emit(k,[sep,b,2^(-2*(1+b)),2^(-2*(1-b)),1-abs(b)])
end do:
fclose(fd):
printf("%s | E21 | 33 cases\n",kernelopts(version)):
