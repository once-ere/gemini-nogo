function clock_particle(filename)
% Definitions and notation for example 11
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
% Two alternatives. A flavor is an internal label of a particle. Call the two
% possibilities A and B. A wave packet is a localized combination of waves. The
% basis moves with the packet to remove its common free evolution.
% Scalar clock. A scalar assigns one real value to each spacetime event. Its
% change u_clock acts as elapsed time. gamma_loss is the loss rate per unit
% clock reading. Dephasing means loss of a stable relative wave angle, without
% changing the two flavor probabilities here.
% Analyzer. The analyzer compares two waves at relative angle delta_scan = 2 pi
% u_clock. A click means a positive reading. V = exp(-gamma_loss u_clock) is the
% fringe visibility, the difference between maximum and minimum click
% probabilities divided by their sum. A click has probability (1 + V
% cos(delta_scan))/2.
% State and purity. A density matrix stores probabilities on its diagonal and
% interference amplitudes elsewhere. Its eigenvalues are the probabilities in
% axes where the matrix is diagonal, here (1 + V)/2 and (1 - V)/2. Purity is
% their squared sum (1 + V^2)/2. A pure state has purity one.
% Reading the program. The local t or tau is u_clock and v is V. A variable
% named px, p or fringe is the click probability at the current angle. The
% smaller eigenvalue (1 - V)/2 is called lambda in MATLAB. It equals the
% minimum probability over all analyzer angles.
% CSV means comma-separated values. Read each row as example number, index k and
% five measured or calculated values. The names in the equations above identify
% physical quantities. The source below uses local variable names for
% intermediate calculations.
% E11. One fermion and a phase scan.
% How does lost contrast affect a detector click?
% Call with a CSV path to choose the output file. Without an argument the file is
% matlab.csv in the working folder.
arguments
    filename (1,:) char = 'matlab.csv'
end
% Scan the clock interval u_clock=k/20. The analyzer turns through angle 2 pi u_clock while the
% initial equal flavor weights stay fixed.
% The off-diagonal coherence is multiplied by exp(-2 u_clock). Project onto the rotating analyzer
% to turn this contrast into a click probability.
k=(0:40)';
t=k/20;
v=exp(-2*t);
px=(1+v.*cos(2*pi*t))/2;
lambda=(1-v)/2;
% The density matrix has eigenvalues (1+V)/2 and (1-V)/2. Sum their squares to obtain
% purity.
values=[t v px lambda.^2+(1-lambda).^2 lambda];
rows=[11+0*k k values];
% CSV order after example and k: Interval, Visibility, Click chance, Purity, Small
% eigenvalue.
assert(isequal(size(rows),[41 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
% fprintf consumes columns. Transpose once so each original row becomes one line of seven
% fields.
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E11 | %d cases passed\n',version,size(rows,1))
end
