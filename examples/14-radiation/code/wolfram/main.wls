(* E14. A quantum source for the expansion. *)
(* Which part of the distribution sources expansion? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* Sample dimensionless momentum x=k/4. Compare two fermion populations whose temperatures *)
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
