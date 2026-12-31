function clock_radiation(filename)
% E14. A quantum source for the expansion.
arguments
    filename (1,:) char = 'matlab.csv'
end
k=(0:48)';
x=k/4;
p=1./(1+exp(x));
m=1./(1+exp(2*x));
normFD=7*pi^4/120*(1+1/16);
values=[x p m .64*x.^3.*(p+m)/normFD (p-m)/4];
rows=[14+0*k k values];
assert(isequal(size(rows),[49 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E14 | %d cases passed\n',version,size(rows,1))
end
