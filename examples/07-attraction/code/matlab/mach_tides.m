function mach_tides(filename)
% Definitions and notation for example 7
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
% Shell and scales. A spherical layer of pressureless matter is labeled by blue
% fraction u_dust = sin(chi)^2, where chi is its angle from the center. S =
% L_dust (1 + s_dust u_dust) is a length. L_dust sets the central length. s_dust
% controls how the profile changes with composition.
% Tidal acceleration. A tide is relative acceleration per unit separation of
% neighboring freely falling particles. Positive stretches, negative squeezes.
% At maximum size b_tide = 1/(8 S^2). Each of two tangential rates K_perp equals
% -b_tide. The radial rate K_r equals b_tide (s_dust u_dust - 1)/(1 + 3 s_dust
% u_dust).
% Focusing. G is Newton's constant and rho is rest mass per proper volume. K_r +
% 2 K_perp = -4 pi G rho. At rest this is the volume acceleration divided by
% volume. The graph divides rates by b_tide, while the table gives the rates
% themselves.
% Weyl curvature. This part of spacetime curvature describes unequal distortions
% beyond the local density contribution. In C_abcd C^abcd, C is the Weyl tensor.
% Raise all four indices with the inverse metric and sum each repeated index
% over four coordinates. This gives (16/3)(K_r - K_perp)^2, in inverse fourth
% powers of length.
% Reading the program. The input u is u_dust. Python inv and MATLAB b are
% b_tide. In C the variable t is the negative of that scale, r is K_r and b is
% 4 pi G rho. In Rust the sample uses t for K_perp. The density column already
% includes 4 pi G.
% CSV means comma-separated values. Read each row as example number, index k and
% five measured or calculated values. The names in the equations above identify
% physical quantities. The source below uses local variable names for
% intermediate calculations.
% E7. Attraction and radial stretching. Length unit L_dust, s_dust=2.
% Can matter stretch radially while its volume shrinks?
% Call with a CSV path to choose the output file. Without an argument the file is
% matlab.csv in the working folder.
arguments
    filename (1,:) char = 'matlab.csv'
end
% Use the maximum-size slice with L_dust=1, s_dust=2 and blue fraction u_dust=k/16. Measure the response
% per unit separation.
% The two angular directions have equal negative tides. Their sum with the radial tide
% must equal minus the scaled density.
k=(0:16)';
u=k/16;
b=1./(8*(1+2*u).^2);
rad=b.*(2*u-1)./(1+6*u);
dens=b.*(3+10*u)./(1+6*u);
assert(all(abs(rad-2*b+dens)<1e-12))
% The radial numerator is proportional to 2 u_dust - 1, so the sign changes halfway along this
% grid.
values=[u -b rad dens 48*(b-dens/3).^2];
rows=[7+0*k k values];
% CSV order after example and k: Fraction u_dust, Angular tide, Radial tide, Scaled density,
% Weyl square.
assert(isequal(size(rows),[17 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
% fprintf consumes columns. Transpose once so each original row becomes one line of seven
% fields.
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E7 | %d cases passed\n',version,size(rows,1))
end
