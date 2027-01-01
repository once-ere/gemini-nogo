function clock_expansion(filename)
% E15. Einstein evolution with the trace anomaly.
% How large is the trace anomaly correction?
% Call with a CSV path to choose the output file. Without an argument the file is
% matlab.csv in the working folder.
arguments
    filename (1,:) char = 'matlab.csv'
end
% Take scale a=1+k/8. The clock contributes 0.36/a^6 and radiation contributes 0.64/a^4.
% Set alpha=11/(48000 pi^2).
% Choose the solution that approaches the classical rate when alpha tends to zero. The
% small relative correction is easier to read in parts per million.
k=(0:32)';
a=1+k/8;
alpha=11/(48000*pi^2);
st=.36./a.^6;
rad=.64./a.^4;
d=st+rad;
x=2*d./(1+sqrt(1-4*alpha*d));
slope=-(3*st+2*rad)./(1-2*alpha*x);
ppm=1e6*alpha*x.^2./(d+sqrt(d.*x));
% For x = H squared, solve x = d + alpha*x*x on the branch near d. Differentiate before
% converting the small relative shift to ppm.
values=[a sqrt(x) slope sqrt(d) ppm];
rows=[15+0*k k values];
% CSV order after example and k: Scale a, Rate H, Derivative, Classical rate, Increase.
assert(isequal(size(rows),[33 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
% fprintf consumes columns. Transpose once so each original row becomes one line of seven
% fields.
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E15 | %d cases passed\n',version,size(rows,1))
end
