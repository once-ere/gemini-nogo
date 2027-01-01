function tidal_cutoff(filename)
% E22. Short-distance sensitivity.
% What changes when we include faster waves?
% Call with a CSV path to choose the output file. Without an argument the file is
% matlab.csv in the working folder.
arguments
    filename (1,:) char = 'matlab.csv'
end
% Set cutoff y=k/4, spectral strength 1/pi, Gaussian width one and response frequency one.
% Take the long-duration limit for sudden switching.
% The raw response includes powers five, three and one of the cutoff. Removing those terms
% isolates a finite remainder. Loss of visibility is a separate calculation.
k=(0:32)';
y=k/4;
raw=y.^5/5-y.^3/3+y-atan(y);
smooth=gammainc(y.^2,3,'lower');
% The Gaussian exponent is the normalized lower incomplete gamma function at shape 3 and
% argument cutoff squared. It saturates at one.
values=[y raw -atan(y) y.^4/(4*pi) smooth];
rows=[22+0*k k values];
% CSV order after example and k: Cutoff, Raw response, Remainder, Sudden loss, Smooth
% loss.
assert(isequal(size(rows),[33 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
% fprintf consumes columns. Transpose once so each original row becomes one line of seven
% fields.
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E22 | %d cases passed\n',version,size(rows,1))
end
