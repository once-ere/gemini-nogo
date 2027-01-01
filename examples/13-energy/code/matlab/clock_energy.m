function clock_energy(filename)
% E13. A control that violates energy conservation.
% Where does the energy balance fail?
% Call with a CSV path to choose the output file. Without an argument the file is
% matlab.csv in the working folder.
arguments
    filename (1,:) char = 'matlab.csv'
end
% Start in the positive X state at time zero. Use clock interval k/16, base energy 2 and
% mixing strengths zero and 0.25.
% The dephasing rule removes X polarization. Only the mixed Hamiltonian assigns energy to
% it, so its mean energy falls without a compensating source.
k=(0:24)';
t=k/16;
H=2*eye(2)+[0 1;1 0]/4;
Q=diag([1,-1])/2;
% The nested commutator supplies the instantaneous energy change independently of the
% cumulative deficit.
comm=@(a,b) a*b-b*a;
% With mixing, the initial energy is 2.25. The last column must grow from zero even when
% the implementation is correct.
values=zeros(numel(k),5);
for j=1:numel(k)
    rho=[1 exp(-2*t(j));exp(-2*t(j)) 1]/2;
    drift=-2*comm(Q,comm(Q,rho));
    energy=trace(H*rho);
    values(j,:)=[t(j) 2*trace(rho) energy trace(H*drift) 2.25-energy];
end
rows=[13+0*k k values];
% CSV order after example and k: Interval, Control, Mixed energy, Rate, Deficit.
assert(isequal(size(rows),[25 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
% fprintf consumes columns. Transpose once so each original row becomes one line of seven
% fields.
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E13 | %d cases passed\n',version,size(rows,1))
end
