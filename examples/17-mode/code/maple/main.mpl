# E17. A tidal oscillator writes a signal. Maple 2025.
# What information remains after the wave returns?
# The batch worksheet sets destination before reading this file. A standalone run writes
# maple.csv.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
# CSV order after example and k: Time, Occupation, Interaction, Overlap, Signal.
emit := proc(k,values)
  global fd;
  fprintf(fd,"17,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
# Use a positive source, an X-polarized pointer and vacuum. Both couplings are 1/4. Sample
# oscillator time t=k pi/16.
# Only one of the two equal pointer branches drives the mode. Its occupation contributes
# with weight one half. A phase difference survives the closed orbit.
for k from 0 to 32 do
    t:=k*Pi/16: n:=(1-cos(t))/4:
    vis:=exp(-n):
    # The phase (t-sin(t))/4 reaches pi/2 after one cycle. Then the signal is one even
    # though the field energy is zero.
    emit(k,[t,n,-n,vis,vis*sin((t-sin(t))/4)])
end do:
fclose(fd):
printf("%s | E17 | 33 cases\n",kernelopts(version)):
