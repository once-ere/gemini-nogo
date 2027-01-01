function echo_history(filename)
% MATLAB R2025b. E1. Expansion and recollapse.
% When does the universe stop growing?
% Call with a CSV path to choose the output file. Without an argument the file is
% matlab.csv in the working folder.
arguments
    filename (1,:) char = 'matlab.csv'
end
A=3; B=4; phi=atan2(A,B);
rows=history(A,B,phi);
% CSV order after example and k: Conformal time, Size, Slope, Age, Residual.
assert(isequal(size(rows),[65 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
% fprintf consumes columns. Transpose once so each original row becomes one line of seven
% fields.
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | %d cases passed\n',version,size(rows,1))
end

function r=history(A,B,phi)
% A=3 and B=4 set the matter content. Divide the conformal lifetime pi + 2 atan(3/4) into
% 64 steps, including both limiting endpoints.
% The scale factor converts conformal intervals to proper time. Its integral gives the age
% and its derivative changes sign at maximum size.
k=(0:64)';
eta=(pi+2*phi)*k/64;
a=A+hypot(A,B)*sin(eta-phi);
p=hypot(A,B)*cos(eta-phi);
age=A*eta+B-hypot(A,B)*cos(eta-phi);
res=p.^2+a.^2-2*A*a-B^2;
assert(norm(res,inf)<1e-11)
% Write a = A + 5 sin(eta-phi). At the midpoint the cosine vanishes, so the derivative
% must be zero.
r=[ones(65,1) k eta a p age res];
end
