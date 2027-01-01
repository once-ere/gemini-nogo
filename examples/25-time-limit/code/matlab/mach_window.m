% Definitions and notation
% Notation and units. k counts rows from zero. An underscore attaches a subscript. The
% entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises
% to a power and sqrt takes the nonnegative square root. An equal sign states equality. A
% minus sign reverses a sign or subtracts. A unit is the reference used to measure a
% quantity.
% Angles and rates. pi is the ratio of circumference to diameter. A radian is an angle
% subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a
% unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds
% contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles
% use radians. The inverse tangent atan and inverse sine asin give the principal angles. A
% subscript plus or minus selects the named alternative.
% Dust and gravity. Dust means freely falling particles with negligible pressure. A shell
% is a spherical layer. Set light speed and central length to one. The fraction u_dust
% labels the shell and is fixed at 24/25. The nonnegative number s_dust changes the length
% profile S = 1 + s_dust u_dust.
% Attraction. The areal radius R gives surface area 4 pi R^2. K_r is radial separation
% acceleration per unit separation. The positive scale b_tide is the magnitude of the
% angular acceleration per unit separation. A positive ratio K_r / b_tide means radial
% stretching at simultaneous rest.
% Trapping. A future trapped sphere has both future light fronts losing area. At the trial
% time t_A the outward front first stops growing during collapse. R then equals twice the
% enclosed gravitational mass in length units. Time t is proper time measured from
% simultaneous rest.
% I1 and the time limit. I1 asks for trapping inside the recovered spacetime. Its central
% worldline ends at t = pi, excluded. Delta_window is pi minus t_A. Only a positive value
% admits this crossing and a later trapped interval for the chosen layer.
% Reading the program. The variable profile or riseIndex is s_dust.
% Multiplying by 24/25 gives rise, the change of S from one. The value trial
% is t_A and remaining is Delta_window. The radius is evaluated at the formal
% crossing. The tide ratio is evaluated at rest.
% CSV means comma-separated values. Each line starts with the example and row numbers,
% followed by profile, trial, remaining, radius, tide.
% Compute the formal crossing first. A nonpositive time left puts the root outside the
% common spacetime. The tide refers to the earlier instant of rest.
function mach_window(filename)
arguments
    filename (1,:) char = 'matlab.csv'
end
% Treat each parameter sample as one row and use elementwise operations.
k=(0:16)';
profile=k/4;
rise=profile*24/25;
trial=(1+rise)*(2*asin(1/5)+2*sqrt(24)/25);
remaining=pi-trial;
radius=2*(1+rise)*(24/25)^1.5;
tide=(rise-1)./(1+3*rise);
assert(all((remaining>0)==(k<=12)))
rows=[25+0*k k profile trial remaining radius tide];
assert(isequal(size(rows),[17 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
% fprintf consumes columns. Transpose once so each original row becomes one line of seven
% fields.
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E25 | %d cases passed\n',version,size(rows,1))
end
