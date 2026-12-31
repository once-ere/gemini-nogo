(* E2. The returning light pulse *)
ClearAll["Global`*"];
aa=3; bb=4; phi=ArcTan[aa/bb]; end=Pi+2 phi;
radius[t_] := aa (1-Cos[t])+bb Sin[t];
age[t_] := aa (t-Sin[t])+bb (1-Cos[t]);
echo=Table[With[{u=phi (k+1)/16},
  {2,k,u-phi,radius[u],radius[u+Pi],radius[u+Pi]/radius[u]-1,
    age[u+Pi]-age[u]}],{k,0,30}];
rows=echo;
If[Dimensions[rows]!={31,7},Exit[2]];
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{35,35}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Scan[(WriteString[out,StringRiffle[Join[ToString /@ Take[#,2],format /@ Drop[#,2]],","],"\n"])&,rows];
Close[out];
Print[$Version," | ",Length[rows]," cases"];
