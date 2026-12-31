(* E3. Two spin structures *)
ClearAll["Global`*"];
level[n_,s_] := s (-1)^n (n+3/2);
spectrum=Table[With[{n=Quotient[k,2],s=(-1)^k},
  {3,k,n,s,level[n,s],(n+1)(n+2),Sqrt[level[n,s]^2+4]}],{k,0,15}];
rows=spectrum;
If[Dimensions[rows]!={16,7},Exit[2]];
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{35,35}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Scan[(WriteString[out,StringRiffle[Join[ToString /@ Take[#,2],format /@ Drop[#,2]],","],"\n"])&,rows];
Close[out];
Print[$Version," | ",Length[rows]," cases"];
