function mach_tube(filename)
% E9. The moving boundary of the trapped spheres. Length unit L, s=2.
arguments
    filename (1,:) char = 'matlab.csv'
end
k=(0:32)';
x=k*pi/64;
u=sin(x).^2;
f=pi-2*x+sin(2*x);
t=(1+2*u).*f;
slope=2*sin(2*x).*f-4*u.*(1+2*u);
radial=2*u.*(1+6*u)+2*sin(2*x).*f;
values=[x t slope radial radial.^2-slope.^2];
rows=[9+0*k k values];
assert(isequal(size(rows),[33 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E9 | %d cases passed\n',version,size(rows,1))
end
