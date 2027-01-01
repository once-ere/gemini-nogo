function mach_wilson(filename)
% E10. Wilson term on an actual radial edge. Length unit L, s=2.
% Does a Wilson link preserve ordinary chirality?
% Call with a CSV path to choose the output file. Without an argument the file is
% matlab.csv in the working folder.
arguments
    filename (1,:) char = 'matlab.csv'
end
% Pair rows at the same angle x=(floor(k/2)+1) pi/64. Even k turns the Wilson term off and
% odd k turns it on.
% Integrate the radial scale along the edge. The kinetic part anticommutes with the
% chirality matrix while the Wilson part contributes a defect of 2r/d.
k=(0:31)';
% A matrix entry contributes its squared magnitude to the Frobenius norm. Pair the same
% distance at r=0 and r=1 to isolate the Wilson effect.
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
% CSV order after example and k: Angle x, Coefficient r, Distance d, Link norm, Chiral
% defect.
assert(isequal(size(rows),[32 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
% fprintf consumes columns. Transpose once so each original row becomes one line of seven
% fields.
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E10 | %d cases passed\n',version,size(rows,1))
end
