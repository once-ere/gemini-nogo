(* E8. Both light fronts on a sphere. *)
(* When are both future light fronts shrinking? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* On the shell u=0.96, use L=1 and s=2. The phase is (k-13) asin(0.2)/5, centered on the *)
(* moment of rest. *)
(* The null expansions compare the shell speed with opposite light directions. Classify a *)
(* future trapped sphere only when both rates are negative. *)
rows=Table[
  e=(k-13) ArcSin[1/5]/5; a=Sqrt[24/25]; t=73/25 (e+Sin[e]);
  radius=73/25 a (1+Cos[e]); v=-a Tan[e/2];
  {e,t,radius,2(v+1/5)/radius,2(v-1/5)/radius},{k,0,26}];
(* The term 0.2 is sqrt(1-u). It enters the two expansions with opposite signs. At k=23 it *)
(* cancels the inward motion. *)
If[Dimensions[rows]=!={27,5} || !MatrixQ[rows,NumericQ],Exit[1]];
(* CSV order after example and k: Phase, Time, Radius, Outward rate, Inward rate. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{35,35}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"8,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E8 | ",Length[rows]," cases"];
