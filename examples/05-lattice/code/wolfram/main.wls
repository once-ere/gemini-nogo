(* E5. Lattice doubling and the Wilson term *)
ClearAll["Global`*"];
corners=Table[Module[{angles=Pi IntegerDigits[k,2,4],w,kin},
  w=Total[1-Cos[angles]]; kin=Total[Sin[angles]^2];
  {5,k,Total[angles]/Pi,Times@@Cos[angles],kin,w,kin+w^2}],{k,0,15}];
rows=corners;
If[Dimensions[rows]!={16,7},Exit[2]];
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{35,35}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Scan[(WriteString[out,StringRiffle[Join[ToString /@ Take[#,2],format /@ Drop[#,2]],","],"\n"])&,rows];
Close[out];
Print[$Version," | ",Length[rows]," cases"];
