(* E14. A quantum source for the expansion. *)
ClearAll["Global`*"];
rows=Table[
  x=k/4; p=1/(Exp[x]+1); m=1/(Exp[2x]+1);
  norm=7 Pi^4 (1+1/16)/120;
  {x,p,m,16 x^3 (p+m)/(25 norm),(p-m)/4},{k,0,48}];
If[Dimensions[rows]=!={49,5} || !MatrixQ[rows,NumericQ],Exit[1]];
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"14,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E14 | ",Length[rows]," cases"];
