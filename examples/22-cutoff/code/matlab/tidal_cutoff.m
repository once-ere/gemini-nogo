function tidal_cutoff(filename)
% E22. Short-distance sensitivity.
arguments
    filename (1,:) char = 'matlab.csv'
end
k=(0:32)';
y=k/4;
raw=y.^5/5-y.^3/3+y-atan(y);
smooth=gammainc(y.^2,3,'lower');
values=[y raw -atan(y) y.^4/(4*pi) smooth];
rows=[22+0*k k values];
assert(isequal(size(rows),[33 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E22 | %d cases passed\n',version,size(rows,1))
end
