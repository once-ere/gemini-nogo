function clock_pairs(filename)
% E12. Two occupied modes and a protected coherence.
arguments
    filename (1,:) char = 'matlab.csv'
end
k=(0:32)';
t=k/32;
q=[1 0 0 -1];
channel=@(i,j) exp(-2*t*(q(i)-q(j))^2);
values=[t channel(1,4) channel(2,3) channel(1,2).^2 channel(1,4)/2];
rows=[12+0*k k values];
assert(isequal(size(rows),[33 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E12 | %d cases passed\n',version,size(rows,1))
end
