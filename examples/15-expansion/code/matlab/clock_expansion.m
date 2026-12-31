function clock_expansion(filename)
% E15. Einstein evolution with the trace anomaly.
arguments
    filename (1,:) char = 'matlab.csv'
end
k=(0:32)';
a=1+k/8;
alpha=11/(48000*pi^2);
st=.36./a.^6;
rad=.64./a.^4;
d=st+rad;
x=2*d./(1+sqrt(1-4*alpha*d));
slope=-(3*st+2*rad)./(1-2*alpha*x);
ppm=1e6*alpha*x.^2./(d+sqrt(d.*x));
values=[a sqrt(x) slope sqrt(d) ppm];
rows=[15+0*k k values];
assert(isequal(size(rows),[33 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E15 | %d cases passed\n',version,size(rows,1))
end
