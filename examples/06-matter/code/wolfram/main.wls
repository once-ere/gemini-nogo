(* E6. Reconstruction from tagged dust. *)
ClearAll["Global`*"];
rows=Table[
  u=k/16; a=1+2u;
  mass=Integrate[(3+10 z) Sqrt[z]/2,{z,0,u}];
  {u,u (3+10u),mass,2 Sqrt[u] a,2+12u},{k,0,16}];
If[Dimensions[rows]=!={17,5} || !MatrixQ[rows,NumericQ],Exit[1]];
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{35,35}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"6,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E6 | ",Length[rows]," cases"];
