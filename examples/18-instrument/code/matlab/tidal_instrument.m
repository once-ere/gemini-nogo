function tidal_instrument(filename)
% E18. Reading and disturbing a source.
arguments
    filename (1,:) char = 'matlab.csv'
end
k=(0:32)';
g=k/128;
theta=pi*g;
m=sin(2*theta);
pos=.4*(1+m);
neg=.1*(1-m);
values=[g m pos+neg (pos-neg)./(pos+neg) .8*cos(2*theta)];
rows=[18+0*k k values];
assert(isequal(size(rows),[33 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E18 | %d cases passed\n',version,size(rows,1))
end
