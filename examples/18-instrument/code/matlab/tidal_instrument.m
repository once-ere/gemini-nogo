function tidal_instrument(filename)
% E18. Reading and disturbing a source.
% What does a sharper reading cost the source?
% Call with a CSV path to choose the output file. Without an argument the file is
% matlab.csv in the working folder.
arguments
    filename (1,:) char = 'matlab.csv'
end
% Set source coupling to 1/4 and pointer coupling to k/128. The initial source
% probabilities are 0.8 and 0.2.
% Weight the two likelihoods by the initial probabilities. Normalize the selected state by
% the chance of that reading. Ignoring the result instead averages both branches.
k=(0:32)';
g=k/128;
theta=pi*g;
m=sin(2*theta);
pos=.4*(1+m);
neg=.1*(1-m);
% The initial mean Z is 0.8-0.2 = 0.6. For strength m the plus chance is (1+0.6m)/2 and
% the selected Z is (0.6+m)/(1+0.6m).
values=[g m pos+neg (pos-neg)./(pos+neg) .8*cos(2*theta)];
rows=[18+0*k k values];
% CSV order after example and k: Coupling, Strength, Plus chance, Selected Z, Average X.
assert(isequal(size(rows),[33 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
% fprintf consumes columns. Transpose once so each original row becomes one line of seven
% fields.
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E18 | %d cases passed\n',version,size(rows,1))
end
