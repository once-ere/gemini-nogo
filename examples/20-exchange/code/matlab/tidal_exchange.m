function tidal_exchange(filename)
% E20. A noncommuting matter interaction.
arguments
    filename (1,:) char = 'matlab.csv'
end
k=(0:24)';
n=(0:31)';
mix=diag(sqrt(1:31)/5,1);
mix=mix+mix';
H=mix+diag(n+1.2*(mod(n,2)==0));
step=expm(-1i*H/4);
psi=zeros(32,1);
psi(1)=1;
values=zeros(numel(k),5);
for j=1:numel(k)
    t=k(j)/4;
    prob=abs(psi).^2;
    pg=sum(prob(2:2:end));
    values(j,:)=[t pg .8*sin(t/sqrt(20))^2 n'*prob real(psi'*mix*psi)];
    psi=step*psi;
end
assert(abs(norm(psi)-1)<1e-12)
rows=[20+0*k k values];
assert(isequal(size(rows),[25 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E20 | %d cases passed\n',version,size(rows,1))
end
