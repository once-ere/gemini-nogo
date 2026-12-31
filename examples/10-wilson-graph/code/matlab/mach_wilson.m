function mach_wilson(filename)
% E10. Wilson term on an actual radial edge. Length unit L, s=2.
arguments
    filename (1,:) char = 'matlab.csv'
end
k=(0:31)';
values=zeros(numel(k),5);
gamma=kron([0 1;1 0],eye(2));
chir=diag([1 1 -1 -1]);
for j=1:numel(k)
    x=(1+floor(k(j)/2))*pi/64;
    r=mod(k(j),2);
    d=integral(@(v) 2*(1+6*sin(v).^2),0,x);
    edge=(gamma-r*eye(4))/(2*d);
    values(j,:)=[x r d norm(edge,'fro') norm(chir*edge+edge*chir,'fro')];
end
rows=[10+0*k k values];
assert(isequal(size(rows),[32 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E10 | %d cases passed\n',version,size(rows,1))
end
