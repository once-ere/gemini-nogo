# E9. The moving boundary of the trapped spheres. Execute in Maple 2025.
# Which points lie on the physical trapping boundary?
# The batch worksheet sets destination before reading this file. A standalone run writes
# maple.csv.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
# CSV order after example and k: Angle x, Time, Slope, Radial scale, Difference.
emit := proc(k,values)
  global fd;
  fprintf(fd,"9,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
# Set L=1 and s=2. Sample material angles x=k pi/64. Apply the open time window 0 < time <
# pi before interpreting the metric.
# Differentiate the crossing time with respect to shell angle. Compare its squared slope
# with the squared radial scale to determine the causal character.
for k from 0 to 32 do
    x := k*Pi/64: u := sin(x)^2:
    arrival := (1+2*sin(z)^2)*(Pi-2*z+sin(2*z)):
    # Differentiate the symbolic curve first. Substitution before differentiation would
    # give a constant.
    slope := eval(diff(arrival,z),z=x):
    radial := 2*u*(3+10*u)+slope:
    # Keep the formal crossings in the CSV so the domain cut is visible. Only k=27 through
    # 31 have 0 < time < pi away from the limiting endpoints.
    emit(k,[x,eval(arrival,z=x),slope,radial,(radial-slope)*(radial+slope)])
end do:
fclose(fd):
printf("%s | E9 | 33 cases\n",kernelopts(version)):
