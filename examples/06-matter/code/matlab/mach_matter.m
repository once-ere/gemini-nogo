function mach_matter(filename)
% E6. Reconstruction from tagged dust. Length unit L, s=2.
% Can matter labels determine distances in this model?
% Call with a CSV path to choose the output file. Without an argument the file is
% matlab.csv in the working folder.
arguments
    filename (1,:) char = 'matlab.csv'
end
% Sample the blue fraction u=k/16. Use central length L=1 and profile parameter s=2 on the
% slice of maximum size.
% The tag count fixes the mass profile. The radial scale measures distance per angular
% step and stays finite even where the areal radius stops increasing.
k=(0:16)';
u=k/16; s=1+2*u;
mass=arrayfun(@(v) integral(@(x) (3+10*x).*sqrt(x)/2,0,v,'RelTol',1e-12,'AbsTol',1e-13),u);
% Integrating (3+10u) sqrt(u)/2 from the center yields (1+2u) u^(3/2). Use the regular
% radial scale at u=1.
values=[u u.*(3+10*u) mass 2*s.*sqrt(u) 2*(1+6*u)];
rows=[6+0*k k values];
% CSV order after example and k: Fraction u, Count w, Mass m, Radius, Radial scale.
assert(isequal(size(rows),[17 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
% fprintf consumes columns. Transpose once so each original row becomes one line of seven
% fields.
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E6 | %d cases passed\n',version,size(rows,1))
end
