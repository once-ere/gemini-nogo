(* Definitions and notation for example 14 *)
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
(* Fermions. A fermion mode is a single available wave state, occupied zero or *)
(* one times. Its mean occupation is the probability of finding it filled. Flavor *)
(* labels A and B distinguish two internal states of equal mass. *)
(* Momentum scale. x_mom is momentum divided by the warmer temperature expressed *)
(* in energy units. k is the row number. n_plus = 1/(exp(x_mom) + 1) and n_minus *)
(* = 1/(exp(2 x_mom) + 1) are thermal occupations of the sum and difference of *)
(* the flavors at temperatures in the ratio two to one. *)
(* Radiation source. The radiation column is 0.64 times 120 x_mom^3 (n_plus + *)
(* n_minus) divided by [7 pi^4 (1 + 1/16)]. Its integral over all nonnegative *)
(* momenta is the dimensionless radiation coefficient r_rad = 0.64. The cooler *)
(* contribution has weight (1/2)^4 = 1/16. The integral includes the tail beyond *)
(* the last row. *)
(* Coherence. An off-diagonal entry of a density matrix gives an interference *)
(* amplitude between different states. Visibility V measures the remaining *)
(* contrast. Here V = 1/2 and coherence is V (n_plus - n_minus)/2. The energy *)
(* depends on the sum, so it cannot determine this difference. *)
(* CSV means comma-separated values. Read each row as example number, index k and *)
(* five measured or calculated values. The names in the equations above identify *)
(* physical quantities. The source below uses local variable names for *)
(* intermediate calculations. *)
(* E14. A quantum source for the expansion. *)
(* Which part of the distribution sources expansion? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* Sample dimensionless momentum x_mom=k/4. Compare two fermion populations whose temperatures *)
(* differ by a factor of two. *)
(* The energy density uses the sum of occupations weighted by momentum cubed. Coherence *)
(* uses their difference, so the two observables need separate columns. *)
rows=Table[
  x=k/4; p=1/(Exp[x]+1); m=1/(Exp[2x]+1);
  norm=7 Pi^4 (1+1/16)/120;
  {x,p,m,16 x^3 (p+m)/(25 norm),(p-m)/4},{k,0,48}];
(* The cooler distribution has half the temperature. Its integrated radiation scales as *)
(* (1/2)^4, explaining the 1/16 normalization. *)
If[Dimensions[rows]=!={49,5} || !MatrixQ[rows,NumericQ],Exit[1]];
(* CSV order after example and k: Momentum, Warmer, Cooler, Radiation, Coherence. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"14,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E14 | ",Length[rows]," cases"];
