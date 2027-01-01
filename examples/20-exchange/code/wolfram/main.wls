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
Do[WriteString[out,"20,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E20 | ",Length[rows]," cases"];
