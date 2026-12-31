(* E1. Expansion and recollapse *)
ClearAll["Global`*"];
aa=3; bb=4; phi=ArcTan[aa/bb]; end=Pi+2 phi;
radius[t_] := aa (1-Cos[t])+bb Sin[t];
age[t_] := aa (t-Sin[t])+bb (1-Cos[t]);
constraint = FullSimplify[radius'[t]^2+radius[t]^2-2 aa radius[t]-bb^2];
If[constraint =!= 0,Exit[1]];
history=Table[With[{u=end k/64},
  {1,k,u,radius[u],radius'[u],age[u],
    constraint}],{k,0,64}];
rows=history;
If[Dimensions[rows]!={65,7},Exit[2]];
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{35,35}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Scan[(WriteString[out,StringRiffle[Join[ToString /@ Take[#,2],format /@ Drop[#,2]],","],"\n"])&,rows];
Close[out];
Print[$Version," | ",Length[rows]," cases"];
