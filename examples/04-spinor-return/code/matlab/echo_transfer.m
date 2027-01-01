function echo_transfer(filename)
% MATLAB R2025b. E4. Spinor evolution over one circuit.
% How much of the spinor moves into its second component?
% Call with a CSV path to choose the output file. Without an argument the file is
% matlab.csv in the working folder.
arguments
    filename (1,:) char = 'matlab.csv'
end
rows=transfer();
% CSV order after example and k: Energy, Real U11, Imaginary U11, Imaginary U21, Transfer.
assert(isequal(size(rows),[32 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
% fprintf consumes columns. Transpose once so each original row becomes one line of seven
% fields.
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | %d cases passed\n',version,size(rows,1))
end

function r=transfer()
r=zeros(32,7);
% Each group of eight rows scans n=0 through 7. The groups use (mass, sign) equal to
% (0,+1), (0,-1), (2,+1) and (2,-1).
% Evolve the first basis vector for pi conformal units. Squaring the magnitude of the
% lower amplitude gives the transfer weight.
for k=0:31
    n=mod(k,8); mu=2*floor(k/16);
    lambda=(-1)^(floor(k/8)+n)*(n+1.5);
    H=[mu lambda;lambda -mu];
    % Apply the matrix exponential directly. Its first column evolves the chosen initial
    % state.
    U=expm(-1i*pi*H);
    assert(norm(U'*U-eye(2))<1e-11)
    % The Hamiltonian squares to energy squared times identity. This gives a sine term
    % divided by energy in the off-diagonal amplitude.
    r(k+1,:)=[4 k max(eig(H)) real(U(1,1)) imag(U(1,1)) imag(U(2,1)) abs(U(2,1))^2];
end
end
