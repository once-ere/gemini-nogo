function clock_energy(filename)
% Definitions and notation for example 13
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
% Operators. I leaves the two components unchanged. Pauli matrix X swaps them
% and Z reverses the sign of the second. q_flavor = Z/2 assigns the two phase
% charges. Applying a matrix to its eigenstate multiplies that state by a
% number. The initial positive X eigenstate is an equal sum of both components.
% Energy. The Hamiltonian H_energy generates time evolution and represents
% energy. H_energy = 2 I is the control. Adding X/4 mixes the two flavors. The
% mean energy is the average predicted over repeated preparations.
% Phase loss. u_clock is elapsed scalar time. gamma_loss is the dephasing rate.
% X polarization, the mean sign of an X reading, decays as V = exp(-gamma_loss
% u_clock). The density matrix stores the state. It commutes with the
% Hamiltonian here, meaning either order of multiplication gives the same
% result.
% Deficit. The mixed mean energy is 2 + V/4. Its slope is -gamma_loss V/4 and
% the deficit is (1 - V)/4. Energy conservation would require another system to
% gain this amount. The unchanged clock supplies no such term.
% Reading the program. The local t or tau is u_clock. H or h includes mixing
% and Q or z is q_flavor. In matrix calculations rho is the two-state density
% matrix. A variable off gives one off-diagonal entry, V/2. The deficit
% subtracts the current mixed energy from its initial value 2.25.
% CSV means comma-separated values. Read each row as example number, index k and
% five measured or calculated values. The names in the equations above identify
% physical quantities. The source below uses local variable names for
% intermediate calculations.
% E13. A control that violates energy conservation.
% Where does the energy balance fail?
% Call with a CSV path to choose the output file. Without an argument the file is
% matlab.csv in the working folder.
arguments
    filename (1,:) char = 'matlab.csv'
end
% Start in the positive X state at time zero. Use clock interval k/16, base energy 2 and
% mixing strengths zero and 0.25.
% The dephasing rule removes X polarization. Only the mixed Hamiltonian assigns energy to
% it, so its mean energy falls without a compensating source.
k=(0:24)';
t=k/16;
H=2*eye(2)+[0 1;1 0]/4;
Q=diag([1,-1])/2;
% The nested commutator supplies the instantaneous energy change independently of the
% cumulative deficit.
comm=@(a,b) a*b-b*a;
% With mixing, the initial energy is 2.25. The last column must grow from zero even when
% the implementation is correct.
values=zeros(numel(k),5);
for j=1:numel(k)
    rho=[1 exp(-2*t(j));exp(-2*t(j)) 1]/2;
    drift=-2*comm(Q,comm(Q,rho));
    energy=trace(H*rho);
    values(j,:)=[t(j) 2*trace(rho) energy trace(H*drift) 2.25-energy];
end
rows=[13+0*k k values];
% CSV order after example and k: Interval, Control, Mixed energy, Rate, Deficit.
assert(isequal(size(rows),[25 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
% fprintf consumes columns. Transpose once so each original row becomes one line of seven
% fields.
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E13 | %d cases passed\n',version,size(rows,1))
end
