function mach_matter(filename)
% E6. Reconstruction from tagged dust. Length unit L, s=2.
arguments
    filename (1,:) char = 'matlab.csv'
end
k=(0:16)';
u=k/16; s=1+2*u;
mass=arrayfun(@(v) integral(@(x) (3+10*x).*sqrt(x)/2,0,v,'RelTol',1e-12,'AbsTol',1e-13),u);
values=[u u.*(3+10*u) mass 2*s.*sqrt(u) 2*(1+6*u)];
rows=[6+0*k k values];
assert(isequal(size(rows),[17 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E6 | %d cases passed\n',version,size(rows,1))
end
