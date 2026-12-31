(* E12. Two occupied modes and a protected coherence. *)
ClearAll["Global`*"];
rows=Table[
  t=k/32; q={1,0,0,-1};
  coeff=Map[Exp[-2t #^2]&,Outer[Subtract,q,q],{2}];
  {t,coeff[[1,4]],coeff[[2,3]],coeff[[1,2]]^2,coeff[[1,4]]/2},{k,0,32}];
If[Dimensions[rows]=!={33,5} || !MatrixQ[rows,NumericQ],Exit[1]];
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"12,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E12 | ",Length[rows]," cases"];
