function tidal_distance(filename)
% E21. How separation spoils a shared phase.
arguments
    filename (1,:) char = 'matlab.csv'
end
k=(0:32)';
x=k*pi/8;
b=arrayfun(@(v) integral(@(u) (5/16)*(1+6*u.^2+u.^4).*cos(v*u),0,1,...
    'AbsTol',1e-14,'RelTol',1e-13),x);
values=[x b 2.^(-2*(1+b)) 2.^(-2*(1-b)) 1-abs(b)];
rows=[21+0*k k values];
assert(isequal(size(rows),[33 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E21 | %d cases passed\n',version,size(rows,1))
end
