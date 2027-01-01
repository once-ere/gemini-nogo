(* Definitions and notation for example 20 *)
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
(* Matter and field. The excited matter state lies 1.2 energy units above its *)
(* ground state. A quantum is one excitation of the wave oscillator. Vacuum means *)
(* zero quanta. t_mode measures time in inverse angular frequency units. A *)
(* transition exchanges energy between matter, field and coupling. *)
(* Interaction. X swaps the two matter levels. b lowers oscillator occupation, *)
(* and its adjoint b dagger raises it. The term 0.2 X (b + b dagger) links *)
(* neighboring occupation numbers with opposite matter states. The interaction *)
(* column is its mean energy. *)
(* Truncation. Parity here fixes the matter level from whether occupation is even *)
(* or odd. The calculation keeps 32 states numbered 0 through 31. Diagonalizing a *)
(* matrix means finding independent patterns with definite energy. Repeating with *)
(* 40 states checks sensitivity to the cutoff. *)
(* Rotating-wave approximation. Keep only transitions that conserve the number of *)
(* matter plus field excitations. Starting excited in vacuum leaves two states. *)
(* The full model also allows both systems to gain or lose a quantum together. *)
(* The ground-state probability times 1.2 must equal field plus interaction *)
(* energy for this initial state. *)
(* Reading the program. The input t is t_mode. The position in the state vector *)
(* counts oscillator quanta from zero. Odd occupation selects the matter ground *)
(* state, so its probability pg or ground sums those weights. In MATLAB mix is *)
(* the interaction matrix and H includes both free energies. *)
(* During export only, the table position starts at one. Subtracting one *)
(* recovers the zero-based row number k. *)
(* CSV means comma-separated values. Read each row as example number, index k and *)
(* five measured or calculated values. The names in the equations above identify *)
(* physical quantities. The source below uses local variable names for *)
(* intermediate calculations. *)
(* E20. A noncommuting matter interaction. *)
(* Where does the energy released by the source go? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* The parity basis is |e,0>, |g,1>, |e,2>, ... . *)
mix=Normal[SparseArray[{Band[{1,2}]->Sqrt[Range[31]]/5,
                         Band[{2,1}]->Sqrt[Range[31]]/5},{32,32}]];
h=mix+DiagonalMatrix[Table[j+If[EvenQ[j],6/5,0],{j,0,31}]];
(* Compute one quarter-time step at high precision and reuse its powers for all 25 samples. *)
step=MatrixExp[N[-I h/4,42]];
(* Start with excited matter and vacuum. Set the gap to 1.2, the coupling to 0.2 and time *)
(* to k/4. Keep field occupations 0 through 31. *)
(* A transition flips the matter state and changes occupation by one. Odd occupations carry *)
(* ground-state probability. Adjacent amplitudes determine interaction energy. *)
rows=Table[
    t=k/4; v=MatrixPower[step,k].UnitVector[32,1];
    probs=Abs[v]^2;
    {t,Total[probs[[2;;-1;;2]]],4 Sin[t/Sqrt[20]]^2/5,
     Range[0,31].probs,Re[Conjugate[v].mix.v]},{k,0,24}];
(* The factor 0.2 sqrt(n+1) connects adjacent levels. Include both directions of each link *)
(* in the expectation of the interaction. *)
If[Dimensions[rows]=!={25,5} || !MatrixQ[rows,NumericQ],Exit[1]];
(* CSV order after example and k: Time, Ground chance, Two-state result, Field energy, *)
(* Interaction. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
(* List positions start at one. The published sample number k starts at zero. *)
Do[WriteString[out,"20,",ToString[k],",",StringRiffle[format /@ rows[[k+1]],","],"\n"],{k,0,Length[rows]-1}];
Close[out];
Print[$Version," | E20 | ",Length[rows]," cases"];
