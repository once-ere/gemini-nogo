function echo_transfer(filename)
% MATLAB R2025b. E4. Spinor evolution over one circuit.
arguments
    filename (1,:) char = 'matlab.csv'
end
rows=transfer();
assert(isequal(size(rows),[32 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | %d cases passed\n',version,size(rows,1))
end

function r=transfer()
r=zeros(32,7);
for k=0:31
    n=mod(k,8); mu=2*floor(k/16);
    lambda=(-1)^(floor(k/8)+n)*(n+1.5);
    H=[mu lambda;lambda -mu];
    U=expm(-1i*pi*H);
    assert(norm(U'*U-eye(2))<1e-11)
    r(k+1,:)=[4 k max(eig(H)) real(U(1,1)) imag(U(1,1)) imag(U(2,1)) abs(U(2,1))^2];
end
end
