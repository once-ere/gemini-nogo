# Definitions and notation for example 20
# Notation and units. k counts rows from zero. An underscore attaches a
# subscript. The entire name identifies the quantity. Neighboring factors
# multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square
# root. An equal sign states equality. A minus sign reverses a sign or
# subtracts. A unit is the reference used to measure a quantity.
# Angles and rates. pi is the ratio of circumference to diameter. A radian is an
# angle subtending one radius of arc. cos and sin give horizontal and vertical
# coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of
# change and an integral adds contributions over an interval. exp uses base e,
# about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan
# and inverse sine asin give the principal angles. A subscript plus or minus
# selects the named alternative.
# Matter and field. The excited matter state lies 1.2 energy units above its
# ground state. A quantum is one excitation of the wave oscillator. Vacuum means
# zero quanta. t_mode measures time in inverse angular frequency units. A
# transition exchanges energy between matter, field and coupling.
# Interaction. X swaps the two matter levels. b lowers oscillator occupation,
# and its adjoint b dagger raises it. The term 0.2 X (b + b dagger) links
# neighboring occupation numbers with opposite matter states. The interaction
# column is its mean energy.
# Truncation. Parity here fixes the matter level from whether occupation is even
# or odd. The calculation keeps 32 states numbered 0 through 31. Diagonalizing a
# matrix means finding independent patterns with definite energy. Repeating with
# 40 states checks sensitivity to the cutoff.
# Rotating-wave approximation. Keep only transitions that conserve the number of
# matter plus field excitations. Starting excited in vacuum leaves two states.
# The full model also allows both systems to gain or lose a quantum together.
# The ground-state probability times 1.2 must equal field plus interaction
# energy for this initial state.
# Reading the program. The input t is t_mode. The position in the state vector
# counts oscillator quanta from zero. Odd occupation selects the matter ground
# state, so its probability pg or ground sums those weights. In MATLAB mix is
# the interaction matrix and H includes both free energies.
# CSV means comma-separated values. Read each row as example number, index k and
# five measured or calculated values. The names in the equations above identify
# physical quantities. The source below uses local variable names for
# intermediate calculations.
# E20. A noncommuting matter interaction. Maple 2025.
# Where does the energy released by the source go?
# The batch worksheet sets destination before reading this file. A standalone run writes
# maple.csv.
if not assigned('destination') then destination := "maple.csv" end if:
Digits := 35:
fd := fopen(destination,WRITE,TEXT):
# CSV order after example and k: Time, Ground chance, Two-state result, Field energy,
# Interaction.
emit := proc(k,values)
  global fd;
  fprintf(fd,"20,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,op(evalf(values)));
end proc:
# A transition flips the matter state and changes occupation by one. Odd occupations carry
# ground-state probability. Adjacent amplitudes determine interaction energy.
state:=Array(0..31,fill=0.0): state[0]:=1.0:
v:=Array(-1..32,fill=0.0): nxt:=Array(0..31):
diagE:=Array(0..31): link:=Array(0..32):
for j from 0 to 31 do
    link[j]:=evalf(sqrt(j)/5):
    diagE[j]:=j+1.2*(1-irem(j,2)):
end do:
# Zero links at both ends and the padded vector prevent transitions beyond the retained 32
# states.
link[32]:=0:
# Start with excited matter and vacuum. Set the gap to 1.2, the coupling to 0.2 and time
# to k/4. Keep field occupations 0 through 31.
for k from 0 to 24 do
    t:=k/4:
    ng:=0: pg:=0: corr:=0:
    for j from 0 to 31 do
        pr:=evalf(abs(state[j])^2):
        ng:=ng+j*pr:
        if irem(j,2)=1 then pg:=pg+pr end if:
        if j>0 then corr:=corr+2*link[j]*Re(conjugate(state[j-1])*state[j]) end if:
    end do:
    # The factor 0.2 sqrt(n+1) connects adjacent levels. Include both directions of each
    # link in the expectation of the interaction.
    emit(k,[t,pg,4*sin(t/sqrt(20))^2/5,ng,corr]):
    # Four Horner steps exp(-iH/16), degree 36, per quarter unit.
    for substep from 1 to 4 do
        for j from 0 to 31 do v[j]:=state[j] end do:
        for taylorIndex from 36 by -1 to 1 do
            for j from 0 to 31 do
                tmp:=diagE[j]*v[j]+link[j]*v[j-1]+link[j+1]*v[j+1]:
                nxt[j]:=state[j]-I*tmp/(16*taylorIndex)
            end do:
            for j from 0 to 31 do v[j]:=nxt[j] end do:
        end do:
        for j from 0 to 31 do state[j]:=v[j] end do:
    end do
end do:
fclose(fd):
printf("%s | E20 | 25 cases\n",kernelopts(version)):
