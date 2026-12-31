function echo_echo(filename)
% MATLAB R2025b. E2. The returning light pulse.
arguments
    filename (1,:) char = 'matlab.csv'
end
A=3; B=4; phi=atan2(A,B);
rows=returns(A,B,phi);
assert(isequal(size(rows),[31 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | %d cases passed\n',version,size(rows,1))
end

function r=returns(A,B,phi)
k=(0:30)';
e=(k+1)*phi/16;
a=@(t) A*(1-cos(t))+B*sin(t);
delay=arrayfun(@(t) integral(a,t,t+pi,'AbsTol',1e-13,'RelTol',1e-13),e);
r=[2+0*k k e-phi a(e) a(e+pi) a(e+pi)./a(e)-1 delay];
end
