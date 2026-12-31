(* E7. Attraction and radial stretching. *)
ClearAll["Global`*"];
rows=Table[
  u=k/16; b=1/(8 (1+2u)^2); q=b (3+10u)/(1+6u);
  {u,-b,2b-q,q,48 (b-q/3)^2},{k,0,16}];
If[Dimensions[rows]=!={17,5} || !MatrixQ[rows,NumericQ],Exit[1]];
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{35,35}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"7,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E7 | ",Length[rows]," cases"];
