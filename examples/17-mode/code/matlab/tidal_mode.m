function tidal_mode(filename)
% E17. A tidal oscillator writes a signal.
% What information remains after the wave returns?
% Call with a CSV path to choose the output file. Without an argument the file is
% matlab.csv in the working folder.
arguments
    filename (1,:) char = 'matlab.csv'
end
% Use a positive source, an X-polarized pointer and vacuum. Both couplings are 1/4. Sample
% oscillator time t=k pi/16.
% Only one of the two equal pointer branches drives the mode. Its occupation contributes
% with weight one half. A phase difference survives the closed orbit.
k=(0:32)';
t=k*pi/16;
a=(exp(-1i*t)-1)/2;
n=abs(a).^2/2;
v=exp(-n);
% The phase (t-sin(t))/4 reaches pi/2 after one cycle. Then the signal is one even though
% the field energy is zero.
values=[t n real(a)/2 v v.*sin((t-sin(t))/4)];
rows=[17+0*k k values];
% CSV order after example and k: Time, Occupation, Interaction, Overlap, Signal.
assert(isequal(size(rows),[33 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
% fprintf consumes columns. Transpose once so each original row becomes one line of seven
% fields.
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E17 | %d cases passed\n',version,size(rows,1))
end
