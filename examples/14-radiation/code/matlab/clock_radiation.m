function clock_radiation(filename)
% Definitions and notation for example 14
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
% Fermions. A fermion mode is a single available wave state, occupied zero or
% one times. Its mean occupation is the probability of finding it filled. Flavor
% labels A and B distinguish two internal states of equal mass.
% Momentum scale. x_mom is momentum divided by the warmer temperature expressed
% in energy units. k is the row number. n_plus = 1/(exp(x_mom) + 1) and n_minus
% = 1/(exp(2 x_mom) + 1) are thermal occupations of the sum and difference of
% the flavors at temperatures in the ratio two to one.
% Radiation source. The radiation column is 0.64 times 120 x_mom^3 (n_plus +
% n_minus) divided by [7 pi^4 (1 + 1/16)]. Its integral over all nonnegative
% momenta is the dimensionless radiation coefficient r_rad = 0.64. The cooler
% contribution has weight (1/2)^4 = 1/16. The integral includes the tail beyond
% the last row.
% Coherence. An off-diagonal entry of a density matrix gives an interference
% amplitude between different states. Visibility V measures the remaining
% contrast. Here V = 1/2 and coherence is V (n_plus - n_minus)/2. The energy
% depends on the sum, so it cannot determine this difference.
% Reading the program. A local x is x_mom. The variables p and m, also called
% plus and minus, are n_plus and n_minus. The constant norm or normFD is the
% integral of their sum weighted by the cube of x. It includes both
% temperatures.
% CSV means comma-separated values. Read each row as example number, index k and
% five measured or calculated values. The names in the equations above identify
% physical quantities. The source below uses local variable names for
% intermediate calculations.
% E14. A quantum source for the expansion.
% Which part of the distribution sources expansion?
% Call with a CSV path to choose the output file. Without an argument the file is
% matlab.csv in the working folder.
arguments
    filename (1,:) char = 'matlab.csv'
end
% Sample dimensionless momentum x_mom=k/4. Compare two fermion populations whose temperatures
% differ by a factor of two.
% The energy density uses the sum of occupations weighted by momentum cubed. Coherence
% uses their difference, so the two observables need separate columns.
k=(0:48)';
x=k/4;
p=1./(1+exp(x));
m=1./(1+exp(2*x));
normFD=7*pi^4/120*(1+1/16);
% The cooler distribution has half the temperature. Its integrated radiation scales as
% (1/2)^4, explaining the 1/16 normalization.
values=[x p m .64*x.^3.*(p+m)/normFD (p-m)/4];
rows=[14+0*k k values];
% CSV order after example and k: Momentum, Warmer, Cooler, Radiation, Coherence.
assert(isequal(size(rows),[49 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
% fprintf consumes columns. Transpose once so each original row becomes one line of seven
% fields.
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E14 | %d cases passed\n',version,size(rows,1))
end
