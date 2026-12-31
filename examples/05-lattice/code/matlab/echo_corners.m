function echo_corners(filename)
% MATLAB R2025b. E5. Lattice doubling and the Wilson term.
arguments
    filename (1,:) char = 'matlab.csv'
end
rows=corners();
assert(isequal(size(rows),[16 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | %d cases passed\n',version,size(rows,1))
end

function r=corners()
k=(0:15)';
u=pi*(dec2bin(k,4)-'0');
h=sum(u/pi,2); kinetic=sum(sin(u).^2,2);
w=sum(1-cos(u),2);
r=[5+0*k k h prod(cos(u),2) kinetic w kinetic+w.^2];
end
