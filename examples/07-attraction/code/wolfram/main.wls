(* E7. Attraction and radial stretching. *)
(* Can matter stretch radially while its volume shrinks? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* Use the maximum-size slice with L=1, s=2 and blue fraction u=k/16. Measure the response *)
(* per unit separation. *)
(* The two angular directions have equal negative tides. Their sum with the radial tide *)
(* must equal minus the scaled density. *)
rows=Table[
  u=k/16; b=1/(8 (1+2u)^2); q=b (3+10u)/(1+6u);
  {u,-b,2b-q,q,48 (b-q/3)^2},{k,0,16}];
(* The radial numerator is proportional to 2u-1, so the sign changes halfway along this *)
(* grid. *)
If[Dimensions[rows]=!={17,5} || !MatrixQ[rows,NumericQ],Exit[1]];
(* CSV order after example and k: Fraction u, Angular tide, Radial tide, Scaled density, *)
(* Weyl square. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{35,35}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"7,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E7 | ",Length[rows]," cases"];
