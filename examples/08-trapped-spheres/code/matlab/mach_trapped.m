function mach_trapped(filename)
% E8. Both light fronts on a sphere. Length unit L, s=2.
% When are both future light fronts shrinking?
% Call with a CSV path to choose the output file. Without an argument the file is
% matlab.csv in the working folder.
arguments
    filename (1,:) char = 'matlab.csv'
end
% On the shell u=0.96, use L=1 and s=2. The phase is (k-13) asin(0.2)/5, centered on the
% moment of rest.
% The null expansions compare the shell speed with opposite light directions. Classify a
% future trapped sphere only when both rates are negative.
k=(0:26)';
e=(k-13)*asin(0.2)/5;
t=2.92*(e+sin(e));
R=2.92*sqrt(0.96)*(1+cos(e));
v=-sqrt(0.96)*sin(e)./(1+cos(e));
% The term 0.2 is sqrt(1-u). It enters the two expansions with opposite signs. At k=23 it
% cancels the inward motion.
values=[e t R 2*(v+0.2)./R 2*(v-0.2)./R];
assert(abs(values(24,4))<1e-13 && values(end,4)<0)
rows=[8+0*k k values];
% CSV order after example and k: Phase, Time, Radius, Outward rate, Inward rate.
assert(isequal(size(rows),[27 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
% fprintf consumes columns. Transpose once so each original row becomes one line of seven
% fields.
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E8 | %d cases passed\n',version,size(rows,1))
end
