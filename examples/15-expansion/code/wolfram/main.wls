(* E15. Einstein evolution with the trace anomaly. *)
(* How large is the trace anomaly correction? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* Take scale a=1+k/8. The clock contributes 0.36/a^6 and radiation contributes 0.64/a^4. *)
(* Set alpha=11/(48000 pi^2). *)
(* Choose the solution that approaches the classical rate when alpha tends to zero. The *)
(* small relative correction is easier to read in parts per million. *)
rows=Table[
  a=1+k/8; alpha=11/(48000 Pi^2);
  st=9/(25 a^6); rad=16/(25 a^4); d=st+rad;
  h=Sqrt[(1-Sqrt[1-4 alpha d])/(2 alpha)];
  {a,h,-(3st+2rad)/(1-2 alpha h^2),Sqrt[d],10^6 (h/Sqrt[d]-1)},{k,0,32}];
(* For x = H squared, solve x = d + alpha*x*x on the branch near d. Differentiate before *)
(* converting the small relative shift to ppm. *)
If[Dimensions[rows]=!={33,5} || !MatrixQ[rows,NumericQ],Exit[1]];
(* CSV order after example and k: Scale a, Rate H, Derivative, Classical rate, Increase. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"15,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E15 | ",Length[rows]," cases"];
