function tidal_pulse(filename)
% E23. An increasingly accurate continuum detector.
arguments
    filename (1,:) char = 'matlab.csv'
end
k=(0:30)';
t=.5+k/4;
p=t.^2./(1+t.^2);
amplitude=1./sqrt(t.*p.*(8*p.^2-20*p+15));
d=pi*(amplitude.*t).^2./(1+t.^2).^3;
values=[t amplitude d -expm1(-4*d)/2 15*sqrt(pi)*d./(4*sqrt(1+t.^2))];
rows=[23+0*k k values];
assert(isequal(size(rows),[31 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E23 | %d cases passed\n',version,size(rows,1))
end
