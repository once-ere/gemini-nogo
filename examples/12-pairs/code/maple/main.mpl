# E12. Two occupied modes and a protected coherence. Maple 2025.
# Which pair of fermions keeps its interference?
# The batch worksheet sets destination before reading this file. A standalone run writes
# maple.csv.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
# CSV order after example and k: Interval, Matching, Opposite, Independent, Negativity.
emit := proc(k,values)
  global fd;
  fprintf(fd,"12,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
# Set the clock interval to k/32. Give the two flavors charges +1/2 and -1/2, with one
# fermion in each of two packets.
# A shared disturbance responds to the squared difference in total charge. Opposite
# arrangements have equal totals, while matching alternatives differ by two.
for k from 0 to 32 do
    t:=k/32:
    gap:=g->exp(-2*t*g^2):
    # The charge gaps for matching and opposite pairs are 2 and 0. For separate noise,
    # multiply two unit-gap factors.
    emit(k,[t,gap(2),gap(0),gap(1)^2,gap(2)/2])
end do:
fclose(fd):
printf("%s | E12 | 33 cases\n",kernelopts(version)):
