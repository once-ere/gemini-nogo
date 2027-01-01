function clock_radiation(filename)
% E14. A quantum source for the expansion.
% Which part of the distribution sources expansion?
% Call with a CSV path to choose the output file. Without an argument the file is
% matlab.csv in the working folder.
arguments
    filename (1,:) char = 'matlab.csv'
end
% Sample dimensionless momentum x=k/4. Compare two fermion populations whose temperatures
% differ by a factor of two.
% The energy density uses the sum of occupations weighted by momentum cubed. Coherence
% uses their difference, so the two observables need separate columns.
k=(0:48)';
x=k/4;
p=1./(1+exp(x));
m=1./(1+exp(2*x));
normFD=7*pi^4/120*(1+1/16);
% The cooler distribution has half the temperature. Its integrated radiation scales as
% (1/2)^4, explaining the 1/16 normalization.
values=[x p m .64*x.^3.*(p+m)/normFD (p-m)/4];
rows=[14+0*k k values];
% CSV order after example and k: Momentum, Warmer, Cooler, Radiation, Coherence.
assert(isequal(size(rows),[49 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
% fprintf consumes columns. Transpose once so each original row becomes one line of seven
% fields.
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E14 | %d cases passed\n',version,size(rows,1))
end
