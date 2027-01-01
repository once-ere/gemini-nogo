function mach_tides(filename)
% E7. Attraction and radial stretching. Length unit L, s=2.
% Can matter stretch radially while its volume shrinks?
% Call with a CSV path to choose the output file. Without an argument the file is
% matlab.csv in the working folder.
arguments
    filename (1,:) char = 'matlab.csv'
end
% Use the maximum-size slice with L=1, s=2 and blue fraction u=k/16. Measure the response
% per unit separation.
% The two angular directions have equal negative tides. Their sum with the radial tide
% must equal minus the scaled density.
k=(0:16)';
u=k/16;
b=1./(8*(1+2*u).^2);
rad=b.*(2*u-1)./(1+6*u);
dens=b.*(3+10*u)./(1+6*u);
assert(all(abs(rad-2*b+dens)<1e-12))
% The radial numerator is proportional to 2u-1, so the sign changes halfway along this
% grid.
values=[u -b rad dens 48*(b-dens/3).^2];
rows=[7+0*k k values];
% CSV order after example and k: Fraction u, Angular tide, Radial tide, Scaled density,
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
