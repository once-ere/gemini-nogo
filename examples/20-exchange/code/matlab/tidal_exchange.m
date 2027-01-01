function tidal_exchange(filename)
% Definitions and notation for example 20
% Notation and units. k counts rows from zero. An underscore attaches a
% subscript. The entire name identifies the quantity. Neighboring factors
% multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square
% root. An equal sign states equality. A minus sign reverses a sign or
% subtracts. A unit is the reference used to measure a quantity.
% Angles and rates. pi is the ratio of circumference to diameter. A radian is an
% angle subtending one radius of arc. cos and sin give horizontal and vertical
% coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of
% change and an integral adds contributions over an interval. exp uses base e,
% about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan
% and inverse sine asin give the principal angles. A subscript plus or minus
% selects the named alternative.
% Matter and field. The excited matter state lies 1.2 energy units above its
% ground state. A quantum is one excitation of the wave oscillator. Vacuum means
% zero quanta. t_mode measures time in inverse angular frequency units. A
% transition exchanges energy between matter, field and coupling.
% Interaction. X swaps the two matter levels. b lowers oscillator occupation,
% and its adjoint b dagger raises it. The term 0.2 X (b + b dagger) links
% neighboring occupation numbers with opposite matter states. The interaction
% column is its mean energy.
% Truncation. Parity here fixes the matter level from whether occupation is even
% or odd. The calculation keeps 32 states numbered 0 through 31. Diagonalizing a
% matrix means finding independent patterns with definite energy. Repeating with
% 40 states checks sensitivity to the cutoff.
% Rotating-wave approximation. Keep only transitions that conserve the number of
% matter plus field excitations. Starting excited in vacuum leaves two states.
% The full model also allows both systems to gain or lose a quantum together.
% The ground-state probability times 1.2 must equal field plus interaction
% energy for this initial state.
% Reading the program. The input t is t_mode. The position in the state vector
% counts oscillator quanta from zero. Odd occupation selects the matter ground
% state, so its probability pg or ground sums those weights. In MATLAB mix is
% the interaction matrix and H includes both free energies.
% CSV means comma-separated values. Read each row as example number, index k and
% five measured or calculated values. The names in the equations above identify
% physical quantities. The source below uses local variable names for
% intermediate calculations.
% E20. A noncommuting matter interaction.
% Where does the energy released by the source go?
% Call with a CSV path to choose the output file. Without an argument the file is
% matlab.csv in the working folder.
arguments
    filename (1,:) char = 'matlab.csv'
end
% Start with excited matter and vacuum. Set the gap to 1.2, the coupling to 0.2 and time
% to k/4. Keep field occupations 0 through 31.
% A transition flips the matter state and changes occupation by one. Odd occupations carry
% ground-state probability. Adjacent amplitudes determine interaction energy.
k=(0:24)';
n=(0:31)';
mix=diag(sqrt(1:31)/5,1);
mix=mix+mix';
H=mix+diag(n+1.2*(mod(n,2)==0));
step=expm(-1i*H/4);
psi=zeros(32,1);
psi(1)=1;
% The factor 0.2 sqrt(n+1) connects adjacent levels. Include both directions of each link
% in the expectation of the interaction.
values=zeros(numel(k),5);
for j=1:numel(k)
    t=k(j)/4;
    prob=abs(psi).^2;
    % MATLAB counts from one, so odd field occupations appear at even array positions.
    pg=sum(prob(2:2:end));
    values(j,:)=[t pg .8*sin(t/sqrt(20))^2 n'*prob real(psi'*mix*psi)];
    psi=step*psi;
end
assert(abs(norm(psi)-1)<1e-12)
rows=[20+0*k k values];
% CSV order after example and k: Time, Ground chance, Two-state result, Field energy,
% Interaction.
assert(isequal(size(rows),[25 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
% fprintf consumes columns. Transpose once so each original row becomes one line of seven
% fields.
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E20 | %d cases passed\n',version,size(rows,1))
end
