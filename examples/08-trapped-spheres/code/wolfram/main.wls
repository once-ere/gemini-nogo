(* E8. Both light fronts on a sphere. *)
ClearAll["Global`*"];
rows=Table[
  e=(k-13) ArcSin[1/5]/5; a=Sqrt[24/25]; t=73/25 (e+Sin[e]);
  radius=73/25 a (1+Cos[e]); v=-a Tan[e/2];
  {e,t,radius,2(v+1/5)/radius,2(v-1/5)/radius},{k,0,26}];
If[Dimensions[rows]=!={27,5} || !MatrixQ[rows,NumericQ],Exit[1]];
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{35,35}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"8,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E8 | ",Length[rows]," cases"];
