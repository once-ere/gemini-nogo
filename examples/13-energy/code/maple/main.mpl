# E13. A control that violates energy conservation. Maple 2025.
# Where does the energy balance fail?
# The batch worksheet sets destination before reading this file. A standalone run writes
# maple.csv.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
# CSV order after example and k: Interval, Control, Mixed energy, Rate, Deficit.
emit := proc(k,values)
  global fd;
  fprintf(fd,"13,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
# Start in the positive X state at time zero. Use clock interval k/16, base energy 2 and
# mixing strengths zero and 0.25.
# The dephasing rule removes X polarization. Only the mixed Hamiltonian assigns energy to
# it, so its mean energy falls without a compensating source.
for k from 0 to 24 do
    t:=k/16:
    e:=2+exp(-2*y)/4:
    current:=subs(y=t,e):
    # With mixing, the initial energy is 2.25. The last column must grow from zero even
    # when the implementation is correct.
    emit(k,[t,2,current,subs(y=t,diff(e,y)),9/4-current])
end do:
fclose(fd):
printf("%s | E13 | 25 cases\n",kernelopts(version)):
