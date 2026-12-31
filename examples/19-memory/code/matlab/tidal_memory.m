function tidal_memory(filename)
% E19. Coherence can return.
arguments
    filename (1,:) char = 'matlab.csv'
end
k=(0:40)';
t=k/10;
f=(1-1i*t).^(-1);
chi=log(2)*(1-real(f.^4));
values=[t chi exp(-chi) 4*log(2)*imag(f.^5) 2.^(-t)];
rows=[19+0*k k values];
assert(isequal(size(rows),[41 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E19 | %d cases passed\n',version,size(rows,1))
end
