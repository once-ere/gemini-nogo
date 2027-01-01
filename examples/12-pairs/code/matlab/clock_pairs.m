function clock_pairs(filename)
% E12. Two occupied modes and a protected coherence.
% Which pair of fermions keeps its interference?
% Call with a CSV path to choose the output file. Without an argument the file is
% matlab.csv in the working folder.
arguments
    filename (1,:) char = 'matlab.csv'
end
% Set the clock interval to k/32. Give the two flavors charges +1/2 and -1/2, with one
% fermion in each of two packets.
% A shared disturbance responds to the squared difference in total charge. Opposite
% arrangements have equal totals, while matching alternatives differ by two.
k=(0:32)';
t=k/32;
q=[1 0 0 -1];
channel=@(i,j) exp(-2*t*(q(i)-q(j))^2);
% The charge gaps for matching and opposite pairs are 2 and 0. For separate noise,
% multiply two unit-gap factors.
values=[t channel(1,4) channel(2,3) channel(1,2).^2 channel(1,4)/2];
rows=[12+0*k k values];
% CSV order after example and k: Interval, Matching, Opposite, Independent, Negativity.
assert(isequal(size(rows),[33 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
% fprintf consumes columns. Transpose once so each original row becomes one line of seven
% fields.
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E12 | %d cases passed\n',version,size(rows,1))
end
