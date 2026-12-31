function mach_tides(filename)
% E7. Attraction and radial stretching. Length unit L, s=2.
arguments
    filename (1,:) char = 'matlab.csv'
end
k=(0:16)';
u=k/16;
b=1./(8*(1+2*u).^2);
rad=b.*(2*u-1)./(1+6*u);
dens=b.*(3+10*u)./(1+6*u);
assert(all(abs(rad-2*b+dens)<1e-12))
values=[u -b rad dens 48*(b-dens/3).^2];
rows=[7+0*k k values];
assert(isequal(size(rows),[17 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E7 | %d cases passed\n',version,size(rows,1))
end
