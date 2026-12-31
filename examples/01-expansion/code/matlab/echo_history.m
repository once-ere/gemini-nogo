function echo_history(filename)
% MATLAB R2025b. E1. Expansion and recollapse.
arguments
    filename (1,:) char = 'matlab.csv'
end
A=3; B=4; phi=atan2(A,B);
rows=history(A,B,phi);
assert(isequal(size(rows),[65 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | %d cases passed\n',version,size(rows,1))
end

function r=history(A,B,phi)
k=(0:64)';
eta=(pi+2*phi)*k/64;
a=A+hypot(A,B)*sin(eta-phi);
p=hypot(A,B)*cos(eta-phi);
age=A*eta+B-hypot(A,B)*cos(eta-phi);
res=p.^2+a.^2-2*A*a-B^2;
assert(norm(res,inf)<1e-11)
r=[ones(65,1) k eta a p age res];
end
