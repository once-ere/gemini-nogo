function clock_energy(filename)
% E13. A control that violates energy conservation.
arguments
    filename (1,:) char = 'matlab.csv'
end
k=(0:24)';
t=k/16;
H=2*eye(2)+[0 1;1 0]/4;
Q=diag([1,-1])/2;
comm=@(a,b) a*b-b*a;
values=zeros(numel(k),5);
for j=1:numel(k)
    rho=[1 exp(-2*t(j));exp(-2*t(j)) 1]/2;
    drift=-2*comm(Q,comm(Q,rho));
    energy=trace(H*rho);
    values(j,:)=[t(j) 2*trace(rho) energy trace(H*drift) 2.25-energy];
end
rows=[13+0*k k values];
assert(isequal(size(rows),[25 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E13 | %d cases passed\n',version,size(rows,1))
end
