(* Definitions and notation for example 18 *)
(* Notation and units. k counts rows from zero. An underscore attaches a *)
(* subscript. The entire name identifies the quantity. Neighboring factors *)
(* multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square *)
(* root. An equal sign states equality. A minus sign reverses a sign or *)
(* subtracts. A unit is the reference used to measure a quantity. *)
(* Angles and rates. pi is the ratio of circumference to diameter. A radian is an *)
(* angle subtending one radius of arc. cos and sin give horizontal and vertical *)
(* coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of *)
(* change and an integral adds contributions over an interval. exp uses base e, *)
(* about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan *)
(* and inverse sine asin give the principal angles. A subscript plus or minus *)
(* selects the named alternative. *)
(* Source and pointer. A source is a two-state system to be measured. A pointer *)
(* is a second system whose final sign supplies a reading. Pauli matrix Z assigns *)
(* +1 and -1 to the source alternatives. X swaps them. Mean Z is the plus *)
(* probability minus the minus probability. Mean X probes interference. *)
(* Strength. g_A and g_B set source and pointer coupling to a wave mode. For g_A *)
(* = 1/4 the measurement strength m_read = sin(2 pi g_B) is the difference in *)
(* plus-reading probabilities for definite source signs. The likelihoods are (1 + *)
(* m_read)/2 and (1 - m_read)/2. *)
(* Conditioning. With initial mean Z equal to 0.6, the chance of a plus reading *)
(* is p_plus = (1 + 0.6 m_read)/2. Selected Z means the mean among runs with that *)
(* reading, (0.6 + m_read)/(1 + 0.6 m_read). This calculation assumes that a *)
(* reading has occurred. It does not explain why one particular result occurred. *)
(* Disturbance and reversal. Average X includes both results. Divide by its *)
(* initial value 0.8 to obtain the retained contrast v_keep. A sharp reading *)
(* distinguishes the signs perfectly. In the reversal test a sharp measurement *)
(* has p_plus equal to the initial plus weight and r_keep is the probability of *)
(* no random projection of the memory. A projection keeps only the recorded *)
(* alternative. *)
(* Reading the program. The input g is g_B, and m is m_read. In C and Python p *)
(* gives p_plus. In Maple pos gives p_plus. In MATLAB pos and neg are the two *)
(* joint probabilities that must be added for p_plus. The last output is the *)
(* initial contrast 0.8 multiplied by v_keep. *)
(* During export only, the table position starts at one. Subtracting one *)
(* recovers the zero-based row number k. *)
(* CSV means comma-separated values. Read each row as example number, index k and *)
(* five measured or calculated values. The names in the equations above identify *)
(* physical quantities. The source below uses local variable names for *)
(* intermediate calculations. *)
(* E18. Reading and disturbing a source. *)
(* What does a sharper reading cost the source? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* Set source coupling to 1/4 and pointer coupling to k/128. The initial source *)
(* probabilities are 0.8 and 0.2. *)
(* Weight the two likelihoods by the initial probabilities. Normalize the selected state by *)
(* the chance of that reading. Ignoring the result instead averages both branches. *)
rows=Table[
    g=k/128; angle=Pi g; m=Sin[2 angle];
    ka=(Cos[angle]+Sin[angle])/Sqrt[2];
    kb=(Cos[angle]-Sin[angle])/Sqrt[2];
    p=(4 ka^2+kb^2)/5;
    {g,m,p,(4 ka^2-kb^2)/(5p),8 ka kb/5},{k,0,32}];
(* The initial mean Z is 0.8-0.2 = 0.6. For strength m_read the plus chance is (1+0.6 m_read)/2 and *)
(* the selected Z is (0.6+m_read)/(1+0.6 m_read). *)
If[Dimensions[rows]=!={33,5} || !MatrixQ[rows,NumericQ],Exit[1]];
(* CSV order after example and k: Coupling, Strength, Plus chance, Selected Z, Average X. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"18,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E18 | ",Length[rows]," cases"];
