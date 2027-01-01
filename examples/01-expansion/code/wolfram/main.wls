(* E1. Expansion and recollapse *)
(* When does the universe stop growing? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
aa=3; bb=4; phi=ArcTan[aa/bb]; end=Pi+2 phi;
radius[t_] := aa (1-Cos[t])+bb Sin[t];
age[t_] := aa (t-Sin[t])+bb (1-Cos[t]);
constraint = FullSimplify[radius'[t]^2+radius[t]^2-2 aa radius[t]-bb^2];
If[constraint =!= 0,Exit[1]];
(* A=3 and B=4 set the matter content. Divide the conformal lifetime pi + 2 atan(3/4) into *)
(* 64 steps, including both limiting endpoints. *)
(* The scale factor converts conformal intervals to proper time. Its integral gives the age *)
(* and its derivative changes sign at maximum size. *)
history=Table[With[{u=end k/64},
  {1,k,u,radius[u],radius'[u],age[u],
    constraint}],{k,0,64}];
rows=history;
(* Write a = A + 5 sin(eta-phi). At the midpoint the cosine vanishes, so the derivative *)
(* must be zero. *)
If[Dimensions[rows]!={65,7},Exit[2]];
(* CSV order after example and k: Conformal time, Size, Slope, Age, Residual. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{35,35}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Scan[(WriteString[out,StringRiffle[Join[ToString /@ Take[#,2],format /@ Drop[#,2]],","],"\n"])&,rows];
Close[out];
Print[$Version," | ",Length[rows]," cases"];
