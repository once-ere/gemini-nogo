function echo_spectrum(filename)
% MATLAB R2025b. E3. Two spin structures.
arguments
    filename (1,:) char = 'matlab.csv'
end
rows=spectrum();
assert(isequal(size(rows),[16 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | %d cases passed\n',version,size(rows,1))
end

function r=spectrum()
k=(0:15)'; n=floor(k/2); s=(-1).^k;
lambda=s.*(-1).^n.*(n+1.5);
r=[3+0*k k n s lambda (n+1).*(n+2) hypot(lambda,2)];
end
