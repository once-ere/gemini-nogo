function clock_particle(filename)
% E11. One fermion and a phase scan.
arguments
    filename (1,:) char = 'matlab.csv'
end
k=(0:40)';
t=k/20;
v=exp(-2*t);
px=(1+v.*cos(2*pi*t))/2;
lambda=(1-v)/2;
values=[t v px lambda.^2+(1-lambda).^2 lambda];
rows=[11+0*k k values];
assert(isequal(size(rows),[41 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E11 | %d cases passed\n',version,size(rows,1))
end
