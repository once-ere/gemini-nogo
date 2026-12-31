function mach_trapped(filename)
% E8. Both light fronts on a sphere. Length unit L, s=2.
arguments
    filename (1,:) char = 'matlab.csv'
end
k=(0:26)';
e=(k-13)*asin(0.2)/5;
t=2.92*(e+sin(e));
R=2.92*sqrt(0.96)*(1+cos(e));
v=-sqrt(0.96)*sin(e)./(1+cos(e));
values=[e t R 2*(v+0.2)./R 2*(v-0.2)./R];
assert(abs(values(24,4))<1e-13 && values(end,4)<0)
rows=[8+0*k k values];
assert(isequal(size(rows),[27 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E8 | %d cases passed\n',version,size(rows,1))
end
