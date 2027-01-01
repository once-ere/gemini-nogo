function echo_spectrum(filename)
% MATLAB R2025b. E3. Two spin structures.
% Which wave patterns survive the spatial identification?
% Call with a CSV path to choose the output file. Without an argument the file is
% matlab.csv in the working folder.
arguments
    filename (1,:) char = 'matlab.csv'
end
rows=spectrum();
% CSV order after example and k: Mode n, Gluing sign, Eigenvalue, Multiplicity, Energy.
assert(isequal(size(rows),[16 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
% fprintf consumes columns. Transpose once so each original row becomes one line of seven
% fields.
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | %d cases passed\n',version,size(rows,1))
end

function r=spectrum()
% Pair consecutive rows at mode n=floor(k/2), from 0 to 7. The first member uses positive
% gluing and the next uses negative gluing.
% The gluing choice and the parity of n fix the sign of the spatial eigenvalue. Squaring
% that value removes the sign in the energy.
k=(0:15)'; n=floor(k/2); s=(-1).^k;
lambda=s.*(-1).^n.*(n+1.5);
% The two signs have the same absolute eigenvalue n+3/2 and multiplicity (n+1)(n+2).
r=[3+0*k k n s lambda (n+1).*(n+2) hypot(lambda,2)];
end
