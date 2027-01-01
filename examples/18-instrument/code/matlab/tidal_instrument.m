function tidal_instrument(filename)
% Definitions and notation for example 18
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
% Source and pointer. A source is a two-state system to be measured. A pointer
% is a second system whose final sign supplies a reading. Pauli matrix Z assigns
% +1 and -1 to the source alternatives. X swaps them. Mean Z is the plus
% probability minus the minus probability. Mean X probes interference.
% Strength. g_source and g_pointer set source and pointer coupling to a wave mode. For g_source
% = 1/4 the measurement strength m_read = sin(2 pi g_pointer) is the difference in
% plus-reading probabilities for definite source signs. The likelihoods are (1 +
% m_read)/2 and (1 - m_read)/2.
% Conditioning. With initial mean Z equal to 0.6, the chance of a plus reading
% is p_plus = (1 + 0.6 m_read)/2. Selected Z means the mean among runs with that
% reading, (0.6 + m_read)/(1 + 0.6 m_read). This calculation assumes that a
% reading has occurred. It does not explain why one particular result occurred.
% Disturbance and reversal. Average X includes both results. Divide by its
% initial value 0.8 to obtain the retained contrast v_keep. A sharp reading
% distinguishes the signs perfectly. In the reversal test a sharp measurement
% has p_plus equal to the initial plus weight and r_keep is the probability of
% no random projection of the memory. A projection keeps only the recorded
% alternative.
% Reading the program. The program uses pointerCoupling in Maple, MATLAB and
% Wolfram, and g_pointer elsewhere. The strength m_read is a difference
% between two conditional probabilities. In MATLAB the two terms pos and neg
% are joint probabilities. Their sum is p_plus. Maple computes that sum
% directly. The last output is 0.8 times v_keep.
% CSV means comma-separated values. Read each row as example number, index k and
% five measured or calculated values. The names in the equations above identify
% physical quantities. The source below uses local variable names for
% intermediate calculations.
% E18. Reading and disturbing a source.
% What does a sharper reading cost the source?
% Call with a CSV path to choose the output file. Without an argument the file is
% matlab.csv in the working folder.
arguments
    filename (1,:) char = 'matlab.csv'
end
% Set source coupling to 1/4 and pointer coupling to k/128. The initial source
% probabilities are 0.8 and 0.2.
% Weight the two likelihoods by the initial probabilities. Normalize the selected state by
% the chance of that reading. Ignoring the result instead averages both branches.
k=(0:32)';
pointerCoupling=k/128;
theta=pi*pointerCoupling;
m=sin(2*theta);
pos=.4*(1+m);
neg=.1*(1-m);
% The initial mean Z is 0.8-0.2 = 0.6. For strength m_read the plus chance is (1+0.6 m_read)/2 and
% the selected Z is (0.6+m_read)/(1+0.6 m_read).
values=[pointerCoupling m pos+neg (pos-neg)./(pos+neg) .8*cos(2*theta)];
rows=[18+0*k k values];
% CSV order after example and k: Coupling, Strength, Plus chance, Selected Z, Average X.
assert(isequal(size(rows),[33 7]) && all(isfinite(rows),'all'))
file=fopen(filename,'wt');
assert(file>=0)
guard=onCleanup(@() fclose(file));
% fprintf consumes columns. Transpose once so each original row becomes one line of seven
% fields.
fprintf(file,'%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n',rows.');
fprintf('MATLAB %s | E18 | %d cases passed\n',version,size(rows,1))
end
