function echo_corners(filename)
% MATLAB R2025b. E5. Lattice doubling and the Wilson term.
% Why does a lattice give extra zero modes?
% Call with a CSV path to choose the output file. Without an argument the file is
% matlab.csv in the working folder.
arguments
    filename (1,:) char = 'matlab.csv'
end
rows=corners();
% CSV order after example and k: Count h, Orientation, Kinetic norm, Wilson mass, Squared
% norm.
assert(isequal(size(rows),[16 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
% fprintf consumes columns. Transpose once so each original row becomes one line of seven
% fields.
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | %d cases passed\n',version,size(rows,1))
end

function r=corners()
% Read k as four binary digits. Each zero selects angle 0 and each one selects pi in a
% flat Euclidean momentum direction.
% The sine vanishes at both ends of each direction. The Wilson term adds two units of mass
% for each pi component, lifting every corner except the origin.
k=(0:15)';
% Subtract the character '0' to convert the four binary digits to numeric flags.
u=pi*(dec2bin(k,4)-'0');
h=sum(u/pi,2); kinetic=sum(sin(u).^2,2);
% Each set bit adds two units of Wilson mass and reverses the orientation.
w=sum(1-cos(u),2);
r=[5+0*k k h prod(cos(u),2) kinetic w kinetic+w.^2];
end
