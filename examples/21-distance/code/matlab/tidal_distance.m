function tidal_distance(filename)
% E21. How separation spoils a shared phase.
% Does separation reverse which pair is protected?
% Call with a CSV path to choose the output file. Without an argument the file is
% matlab.csv in the working folder.
arguments
    filename (1,:) char = 'matlab.csv'
end
% Use parallel quadrupoles separated along the third axis. Sample separation in phase
% units x=k pi/8 for one narrow band.
% Average the direction-dependent cosine with the projected polarization weight. Normalize
% the result to one at zero distance before computing the two visibilities.
k=(0:32)';
x=k*pi/8;
b=arrayfun(@(v) integral(@(u) (5/16)*(1+6*u.^2+u.^4).*cos(v*u),0,1,...
    'AbsTol',1e-14,'RelTol',1e-13),x);
% The even angular polynomial integrates to 16/5 on [0,1]. Its reciprocal normalizes the
% cosine average to one at zero separation.
values=[x b 2.^(-2*(1+b)) 2.^(-2*(1-b)) 1-abs(b)];
rows=[21+0*k k values];
% CSV order after example and k: Separation, Correlation, Matching, Opposite, Small
% eigenvalue.
assert(isequal(size(rows),[33 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
% fprintf consumes columns. Transpose once so each original row becomes one line of seven
% fields.
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E21 | %d cases passed\n',version,size(rows,1))
end
