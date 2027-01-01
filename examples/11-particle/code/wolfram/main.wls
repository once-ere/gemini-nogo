(* E11. One fermion and a phase scan. *)
(* How does lost contrast affect a detector click? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* Scan the clock interval u=k/20. The analyzer turns through angle 2 pi u while the *)
(* initial equal flavor weights stay fixed. *)
(* The off-diagonal coherence is multiplied by exp(-2u). Project onto the rotating analyzer *)
(* to turn this contrast into a click probability. *)
rows=Table[
  t=k/20; v=Exp[-2t];
  rho={{1,v},{v,1}}/2; analyzer={1,Exp[I 2 Pi t]}/Sqrt[2];
  {t,v,ComplexExpand[Re[Conjugate[analyzer].rho.analyzer]],Tr[rho.rho],(1-v)/2},{k,0,40}];
(* The density matrix has eigenvalues (1+V)/2 and (1-V)/2. Sum their squares to obtain *)
(* purity. *)
If[Dimensions[rows]=!={41,5} || !MatrixQ[rows,NumericQ],Exit[1]];
(* CSV order after example and k: Interval, Visibility, Click chance, Purity, Small *)
(* eigenvalue. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"11,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E11 | ",Length[rows]," cases"];
