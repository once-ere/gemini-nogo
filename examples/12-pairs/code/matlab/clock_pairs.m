function clock_pairs(filename)
% Definitions and notation for example 12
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
% Two packets. A fermion is a particle for which exchanging two identical
% particles reverses the wave amplitude's sign. Each of two localized packets
% holds one fermion. Its two possible internal labels A and B carry numerical
% charges +1/2 and -1/2 that control how phases rotate.
% Paired alternatives. Write the left label first. Matching compares AA with BB,
% whose charges sum to +1 and -1. Opposite compares AB with BA, each of total
% charge zero. The plus sign between alternatives means coherent addition of
% amplitudes, each weighted by 1/sqrt(2) for a normalized equal pair.
% Contrast. u_clock is elapsed scalar clock reading. gamma_loss sets the
% dephasing rate. One shared random phase multiplies interference by
% exp(-gamma_loss u_clock times the squared total charge difference).
% Independent phases instead add the two squared local differences. Visibility V
% is the remaining fraction of initial contrast.
% Negativity. Each occupied packet acts as a qubit, a two-state system.
% Transpose the density matrix in just the right label. The sum of absolute
% values of its negative eigenvalues measures entanglement. For the matching
% state this equals half its visibility. Sixteen occupations count all empty or
% filled choices for four single-particle states.
% Reading the program. The time t or tau is u_clock. An array q lists total
% charges of AA, AB, BA and BB in that order. The argument of the exponential
% depends on the square of a difference of entries. Read the last output as
% half the matching contrast.
% CSV means comma-separated values. Read each row as example number, index k and
% five measured or calculated values. The names in the equations above identify
% physical quantities. The source below uses local variable names for
% intermediate calculations.
% E12. Two occupied modes and a protected coherence.
% Which pair of fermions keeps its interference?
% Call with a CSV path to choose the output file. Without an argument the file is
% matlab.csv in the working folder.
arguments
    filename (1,:) char = 'matlab.csv'
end
% Set the clock interval to k/32. Give the two flavors charges +1/2 and -1/2, with one
% fermion in each of two packets.
% A shared disturbance responds to the squared difference in total charge. Opposite
% arrangements have equal totals, while matching alternatives differ by two.
k=(0:32)';
t=k/32;
q=[1 0 0 -1];
channel=@(i,j) exp(-2*t*(q(i)-q(j))^2);
% The charge gaps for matching and opposite pairs are 2 and 0. For separate noise,
% multiply two unit-gap factors.
values=[t channel(1,4) channel(2,3) channel(1,2).^2 channel(1,4)/2];
rows=[12+0*k k values];
% CSV order after example and k: Interval, Matching, Opposite, Independent, Negativity.
assert(isequal(size(rows),[33 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
% fprintf consumes columns. Transpose once so each original row becomes one line of seven
% fields.
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E12 | %d cases passed\n',version,size(rows,1))
end
