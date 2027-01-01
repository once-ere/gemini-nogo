# E18. Reading and disturbing a source. Maple 2025.
# What does a sharper reading cost the source?
# The batch worksheet sets destination before reading this file. A standalone run writes
# maple.csv.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
# CSV order after example and k: Coupling, Strength, Plus chance, Selected Z, Average X.
emit := proc(k,values)
  global fd;
  fprintf(fd,"18,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
# Set source coupling to 1/4 and pointer coupling to k/128. The initial source
# probabilities are 0.8 and 0.2.
# Weight the two likelihoods by the initial probabilities. Normalize the selected state by
# the chance of that reading. Ignoring the result instead averages both branches.
for k from 0 to 32 do
    g:=k/128: m:=sin(2*Pi*g): pos:=(5+3*m)/10:
    # The initial mean Z is 0.8-0.2 = 0.6. For strength m the plus chance is (1+0.6m)/2
    # and the selected Z is (0.6+m)/(1+0.6m).
    emit(k,[g,m,pos,(3+5*m)/(5+3*m),4*cos(2*Pi*g)/5])
end do:
fclose(fd):
printf("%s | E18 | 33 cases\n",kernelopts(version)):
