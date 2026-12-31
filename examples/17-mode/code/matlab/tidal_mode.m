function tidal_mode(filename)
% E17. A tidal oscillator writes a signal.
arguments
    filename (1,:) char = 'matlab.csv'
end
k=(0:32)';
t=k*pi/16;
a=(exp(-1i*t)-1)/2;
n=abs(a).^2/2;
v=exp(-n);
values=[t n real(a)/2 v v.*sin((t-sin(t))/4)];
rows=[17+0*k k values];
assert(isequal(size(rows),[33 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E17 | %d cases passed\n',version,size(rows,1))
end
