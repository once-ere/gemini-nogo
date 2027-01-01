function clock_particle(filename)
% E11. One fermion and a phase scan.
% How does lost contrast affect a detector click?
% Call with a CSV path to choose the output file. Without an argument the file is
% matlab.csv in the working folder.
arguments
    filename (1,:) char = 'matlab.csv'
end
% Scan the clock interval u=k/20. The analyzer turns through angle 2 pi u while the
% initial equal flavor weights stay fixed.
% The off-diagonal coherence is multiplied by exp(-2u). Project onto the rotating analyzer
% to turn this contrast into a click probability.
k=(0:40)';
t=k/20;
v=exp(-2*t);
px=(1+v.*cos(2*pi*t))/2;
lambda=(1-v)/2;
% The density matrix has eigenvalues (1+V)/2 and (1-V)/2. Sum their squares to obtain
% purity.
values=[t v px lambda.^2+(1-lambda).^2 lambda];
rows=[11+0*k k values];
% CSV order after example and k: Interval, Visibility, Click chance, Purity, Small
% eigenvalue.
assert(isequal(size(rows),[41 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
% fprintf consumes columns. Transpose once so each original row becomes one line of seven
% fields.
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E11 | %d cases passed\n',version,size(rows,1))
end
