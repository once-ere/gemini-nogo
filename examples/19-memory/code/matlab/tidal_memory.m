function tidal_memory(filename)
% E19. Coherence can return.
% Can an interference pattern partly return?
% Call with a CSV path to choose the output file. Without an argument the file is
% matlab.csv in the working folder.
arguments
    filename (1,:) char = 'matlab.csv'
end
% Use elapsed time x=k/10 in inverse cutoff units. Set the force difference to one and
% normalize the late contrast to one half.
% The field spectrum fixes a time-dependent loss exponent. A negative slope of this
% exponent lets the contrast rise even when the spectrum is positive.
k=(0:40)';
t=k/10;
f=(1-1i*t).^(-1);
chi=log(2)*(1-real(f.^4));
% The fourth power comes from integrating frequency cubed with an exponential cutoff.
% Differentiation brings in the fifth power.
values=[t chi exp(-chi) 4*log(2)*imag(f.^5) 2.^(-t)];
rows=[19+0*k k values];
% CSV order after example and k: Time, Exponent, Visibility, Slope, Constant rate.
assert(isequal(size(rows),[41 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
% fprintf consumes columns. Transpose once so each original row becomes one line of seven
% fields.
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E19 | %d cases passed\n',version,size(rows,1))
end
