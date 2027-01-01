function mach_wilson(filename)
% Definitions and notation for example 10
% Notation and units. k counts rows from zero. An underscore attaches a
% subscript. The entire name identifies the quantity. Neighboring factors
% multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square
% root. An equal sign states equality. A minus sign reverses a sign or
% subtracts. A unit is the reference used to measure a quantity.
% Angles and rates. pi is the ratio of circumference to diameter. A radian is an
% angle subtending one radius of arc. cos and sin give horizontal and vertical
% coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of
% change and an integral adds contributions over an interval. exp uses base e,
% about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan
% and inverse sine asin give the principal angles. A subscript plus or minus
% selects the named alternative.
% Geodesic edge. An edge joins two points along a locally straight spatial path.
% chi is its endpoint angle. With central length L_dust = 1 and density
% parameter s_dust = 2, integrating radial distance per angle gives d_edge = 8
% chi - 3 sin(2 chi). j_edge = floor(k/2) + 1 counts distances. floor rounds
% down.
% Dirac matrix. A spinor is a column of amplitudes transformed by rotations. In
% axes carried parallel along the edge, gamma_n is the four-component derivative
% matrix in its direction. I is the identity. The link between distinct sites
% D_edge = (gamma_n - r_W I)/(2 d_edge) couples the two endpoints. The Wilson
% coefficient r_W adds a scalar term.
% Chirality. gamma_5 distinguishes the two handed parts of a spinor. Ordinary
% chiral symmetry requires gamma_5 D_edge + D_edge gamma_5 = 0. The left side is
% the anticommutator. It measures failure of this condition when nonzero.
% Matrix sizes. The Frobenius norm is the square root of the sum of squared
% absolute entries. It gives sqrt(1 + r_W^2)/d_edge for the link and 2
% abs(r_W)/d_edge for the anticommutator. sqrt means positive square root and
% abs means absolute value.
% Reading the program. In this calculation the link is one off-diagonal block
% of the graph operator. A local x is chi, r is r_W and d is d_edge. The two
% choices of matrix ordering exchange which pair of components is adjacent.
% This leaves both sums of squared entries unchanged.
% CSV means comma-separated values. Read each row as example number, index k and
% five measured or calculated values. The names in the equations above identify
% physical quantities. The source below uses local variable names for
% intermediate calculations.
% E10. Wilson term on an actual radial edge. Length unit L_dust, s_dust=2.
% Does a Wilson link preserve ordinary chirality?
% Call with a CSV path to choose the output file. Without an argument the file is
% matlab.csv in the working folder.
arguments
    filename (1,:) char = 'matlab.csv'
end
% Pair rows at the same angle chi=(floor(k/2)+1) pi/64. Even k turns the Wilson term off and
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
% CSV order after example and k: Angle chi, Coefficient r_W, Distance d_edge, Link norm, Chiral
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
