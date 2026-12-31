(* E15. Einstein evolution with the trace anomaly. *)
ClearAll["Global`*"];
rows=Table[
  a=1+k/8; alpha=11/(48000 Pi^2);
  st=9/(25 a^6); rad=16/(25 a^4); d=st+rad;
  h=Sqrt[(1-Sqrt[1-4 alpha d])/(2 alpha)];
  {a,h,-(3st+2rad)/(1-2 alpha h^2),Sqrt[d],10^6 (h/Sqrt[d]-1)},{k,0,32}];
If[Dimensions[rows]=!={33,5} || !MatrixQ[rows,NumericQ],Exit[1]];
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"15,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E15 | ",Length[rows]," cases"];
