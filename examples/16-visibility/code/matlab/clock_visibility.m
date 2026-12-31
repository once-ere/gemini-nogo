function clock_visibility(filename)
% E16. Residual visibility at late times.
arguments
    filename (1,:) char = 'matlab.csv'
end
k=(0:32)';
z=1-k/32;
alpha=11/(48000*pi^2);
b=@(x,r) r+.36*x.^2;
f=@(x,r) .6*sqrt((1+sqrt(1-4*alpha*x.^4.*b(x,r)))./(2*b(x,r)));
clocks=zeros(numel(k),3);
r=[.16 .64 2.56];
for j=2:numel(k)
    for h=1:3
        clocks(j,h)=integral(@(x) f(x,r(h)),z(j),1,'AbsTol',1e-14,'RelTol',1e-13);
    end
end
values=[z clocks(:,2) exp(-2*clocks)];
rows=[16+0*k k values];
assert(isequal(size(rows),[33 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E16 | %d cases passed\n',version,size(rows,1))
end
