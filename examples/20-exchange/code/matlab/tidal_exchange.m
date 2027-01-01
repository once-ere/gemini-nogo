function tidal_exchange(filename)
% E20. A noncommuting matter interaction.
% Where does the energy released by the source go?
% Call with a CSV path to choose the output file. Without an argument the file is
% matlab.csv in the working folder.
arguments
    filename (1,:) char = 'matlab.csv'
end
% Start with excited matter and vacuum. Set the gap to 1.2, the coupling to 0.2 and time
% to k/4. Keep field occupations 0 through 31.
% A transition flips the matter state and changes occupation by one. Odd occupations carry
% ground-state probability. Adjacent amplitudes determine interaction energy.
k=(0:24)';
n=(0:31)';
mix=diag(sqrt(1:31)/5,1);
mix=mix+mix';
H=mix+diag(n+1.2*(mod(n,2)==0));
step=expm(-1i*H/4);
psi=zeros(32,1);
psi(1)=1;
% The factor 0.2 sqrt(n+1) connects adjacent levels. Include both directions of each link
% in the expectation of the interaction.
values=zeros(numel(k),5);
for j=1:numel(k)
    t=k(j)/4;
    prob=abs(psi).^2;
    % MATLAB counts from one, so odd field occupations appear at even array positions.
    pg=sum(prob(2:2:end));
    values(j,:)=[t pg .8*sin(t/sqrt(20))^2 n'*prob real(psi'*mix*psi)];
    psi=step*psi;
end
assert(abs(norm(psi)-1)<1e-12)
rows=[20+0*k k values];
% CSV order after example and k: Time, Ground chance, Two-state result, Field energy,
% Interaction.
assert(isequal(size(rows),[25 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
% fprintf consumes columns. Transpose once so each original row becomes one line of seven
% fields.
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E20 | %d cases passed\n',version,size(rows,1))
end
