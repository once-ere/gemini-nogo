function tidal_pulse(filename)
% E23. An increasingly accurate continuum detector.
% Can slower pulses reduce both errors and radiation?
% Call with a CSV path to choose the output file. Without an argument the file is
% matlab.csv in the working folder.
arguments
    filename (1,:) char = 'matlab.csv'
end
% Set width T=0.5+k/4. Use coincident detector profiles, a Gaussian envelope, unit
% spectral strength and zero residual direct phase.
% Adjust the amplitude at each width to keep the two-body angle at pi/4. The remaining
% field displacement sets both the readout error and radiated energy.
k=(0:30)';
t=.5+k/4;
p=t.^2./(1+t.^2);
amplitude=1./sqrt(t.*p.*(8*p.^2-20*p+15));
d=pi*(amplitude.*t).^2./(1+t.^2).^3;
% Writing p = T^2/(1+T^2) keeps the phase polynomial bounded. Fix the phase before
% evaluating the error, otherwise weaker readings can look cheaper.
values=[t amplitude d -expm1(-4*d)/2 15*sqrt(pi)*d./(4*sqrt(1+t.^2))];
rows=[23+0*k k values];
% CSV order after example and k: Width T, Amplitude, Noise d, Error chance, Energy.
assert(isequal(size(rows),[31 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
% fprintf consumes columns. Transpose once so each original row becomes one line of seven
% fields.
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E23 | %d cases passed\n',version,size(rows,1))
end
