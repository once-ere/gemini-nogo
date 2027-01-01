(* E12. Two occupied modes and a protected coherence. *)
(* Which pair of fermions keeps its interference? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* Set the clock interval to k/32. Give the two flavors charges +1/2 and -1/2, with one *)
(* fermion in each of two packets. *)
(* A shared disturbance responds to the squared difference in total charge. Opposite *)
(* arrangements have equal totals, while matching alternatives differ by two. *)
rows=Table[
  t=k/32; q={1,0,0,-1};
  coeff=Map[Exp[-2t #^2]&,Outer[Subtract,q,q],{2}];
  {t,coeff[[1,4]],coeff[[2,3]],coeff[[1,2]]^2,coeff[[1,4]]/2},{k,0,32}];
(* The charge gaps for matching and opposite pairs are 2 and 0. For separate noise, *)
(* multiply two unit-gap factors. *)
If[Dimensions[rows]=!={33,5} || !MatrixQ[rows,NumericQ],Exit[1]];
(* CSV order after example and k: Interval, Matching, Opposite, Independent, Negativity. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"12,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E12 | ",Length[rows]," cases"];
