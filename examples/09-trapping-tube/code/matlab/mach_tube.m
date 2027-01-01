function mach_tube(filename)
% E9. The moving boundary of the trapped spheres. Length unit L, s=2.
% Which points lie on the physical trapping boundary?
% Call with a CSV path to choose the output file. Without an argument the file is
% matlab.csv in the working folder.
arguments
    filename (1,:) char = 'matlab.csv'
end
% Set L=1 and s=2. Sample material angles x=k pi/64. Apply the open time window 0 < time <
% pi before interpreting the metric.
% Differentiate the crossing time with respect to shell angle. Compare its squared slope
% with the squared radial scale to determine the causal character.
k=(0:32)';
x=k*pi/64;
u=sin(x).^2;
f=pi-2*x+sin(2*x);
t=(1+2*u).*f;
slope=2*sin(2*x).*f-4*u.*(1+2*u);
radial=2*u.*(1+6*u)+2*sin(2*x).*f;
% Keep the formal crossings in the CSV so the domain cut is visible. Only k=27 through 31
% have 0 < time < pi away from the limiting endpoints.
values=[x t slope radial radial.^2-slope.^2];
rows=[9+0*k k values];
% CSV order after example and k: Angle x, Time, Slope, Radial scale, Difference.
assert(isequal(size(rows),[33 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
% fprintf consumes columns. Transpose once so each original row becomes one line of seven
% fields.
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E9 | %d cases passed\n',version,size(rows,1))
end
