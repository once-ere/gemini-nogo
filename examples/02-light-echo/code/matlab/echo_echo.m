function echo_echo(filename)
% MATLAB R2025b. E2. The returning light pulse.
% Can a returning light pulse change color?
% Call with a CSV path to choose the output file. Without an argument the file is
% matlab.csv in the working folder.
arguments
    filename (1,:) char = 'matlab.csv'
end
A=3; B=4; phi=atan2(A,B);
rows=returns(A,B,phi);
% CSV order after example and k: Offset, Launch size, Return size, Redshift, Delay.
assert(isequal(size(rows),[31 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
% fprintf consumes columns. Transpose once so each original row becomes one line of seven
% fields.
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | %d cases passed\n',version,size(rows,1))
end

function r=returns(A,B,phi)
% Use A=3, B=4 and phi=atan(3/4). Launch at (k+1) phi/16 and receive pi conformal time
% units later.
% A ray returns to the same spatial point at a later event. The size ratio sets its
% redshift while the difference of integrated ages gives the delay.
k=(0:30)';
e=(k+1)*phi/16;
a=@(t) A*(1-cos(t))+B*sin(t);
% Numerically integrate along each ray. This checks the primitive used in other languages.
delay=arrayfun(@(t) integral(a,t,t+pi,'AbsTol',1e-13,'RelTol',1e-13),e);
% The phase shift pi reverses the sine about the mean radius 3. The two sizes must add to
% 6.
r=[2+0*k k e-phi a(e) a(e+pi) a(e+pi)./a(e)-1 delay];
end
