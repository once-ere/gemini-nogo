(* E6. Reconstruction from tagged dust. *)
(* Can matter labels determine distances in this model? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* Sample the blue fraction u=k/16. Use central length L=1 and profile parameter s=2 on the *)
(* slice of maximum size. *)
(* The tag count fixes the mass profile. The radial scale measures distance per angular *)
(* step and stays finite even where the areal radius stops increasing. *)
rows=Table[
  u=k/16; a=1+2u;
  mass=Integrate[(3+10 z) Sqrt[z]/2,{z,0,u}];
  {u,u (3+10u),mass,2 Sqrt[u] a,2+12u},{k,0,16}];
(* Integrating (3+10u) sqrt(u)/2 from the center yields (1+2u) u^(3/2). Use the regular *)
(* radial scale at u=1. *)
If[Dimensions[rows]=!={17,5} || !MatrixQ[rows,NumericQ],Exit[1]];
(* CSV order after example and k: Fraction u, Count w, Mass m, Radius, Radial scale. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{35,35}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"6,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E6 | ",Length[rows]," cases"];
