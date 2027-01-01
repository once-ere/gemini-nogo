(* E2. The returning light pulse *)
(* Can a returning light pulse change color? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
aa=3; bb=4; phi=ArcTan[aa/bb]; end=Pi+2 phi;
radius[t_] := aa (1-Cos[t])+bb Sin[t];
age[t_] := aa (t-Sin[t])+bb (1-Cos[t]);
(* Use A=3, B=4 and phi=atan(3/4). Launch at (k+1) phi/16 and receive pi conformal time *)
(* units later. *)
(* A ray returns to the same spatial point at a later event. The size ratio sets its *)
(* redshift while the difference of integrated ages gives the delay. *)
echo=Table[With[{u=phi (k+1)/16},
  {2,k,u-phi,radius[u],radius[u+Pi],radius[u+Pi]/radius[u]-1,
    age[u+Pi]-age[u]}],{k,0,30}];
rows=echo;
(* The phase shift pi reverses the sine about the mean radius 3. The two sizes must add to *)
(* 6. *)
If[Dimensions[rows]!={31,7},Exit[2]];
(* CSV order after example and k: Offset, Launch size, Return size, Redshift, Delay. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{35,35}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Scan[(WriteString[out,StringRiffle[Join[ToString /@ Take[#,2],format /@ Drop[#,2]],","],"\n"])&,rows];
Close[out];
Print[$Version," | ",Length[rows]," cases"];
