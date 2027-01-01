# E11. One fermion and a phase scan. Maple 2025.
# How does lost contrast affect a detector click?
# The batch worksheet sets destination before reading this file. A standalone run writes
# maple.csv.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
# CSV order after example and k: Interval, Visibility, Click chance, Purity, Small
# eigenvalue.
emit := proc(k,values)
  global fd;
  fprintf(fd,"11,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
# Scan the clock interval u=k/20. The analyzer turns through angle 2 pi u while the
# initial equal flavor weights stay fixed.
# The off-diagonal coherence is multiplied by exp(-2u). Project onto the rotating analyzer
# to turn this contrast into a click probability.
for k from 0 to 40 do
    t:=k/20: v:=exp(-2*t):
    p:=(1+v*cos(2*Pi*t))/2:
    weights:=[(1-v)/2,(1+v)/2]:
    # The density matrix has eigenvalues (1+V)/2 and (1-V)/2. Sum their squares to obtain
    # purity.
    emit(k,[t,v,p,add(j^2,j in weights),weights[1]])
end do:
fclose(fd):
printf("%s | E11 | 41 cases\n",kernelopts(version)):
