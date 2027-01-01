(* E5. Lattice doubling and the Wilson term *)
(* Why does a lattice give extra zero modes? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* Read k as four binary digits. Each zero selects angle 0 and each one selects pi in a *)
(* flat Euclidean momentum direction. *)
(* The sine vanishes at both ends of each direction. The Wilson term adds two units of mass *)
(* for each pi component, lifting every corner except the origin. *)
corners=Table[Module[{angles=Pi IntegerDigits[k,2,4],w,kin},
  w=Total[1-Cos[angles]]; kin=Total[Sin[angles]^2];
  {5,k,Total[angles]/Pi,Times@@Cos[angles],kin,w,kin+w^2}],{k,0,15}];
rows=corners;
(* The number of set bits gives the Wilson mass divided by two. Flipping a bit reverses the *)
(* orientation. *)
If[Dimensions[rows]!={16,7},Exit[2]];
(* CSV order after example and k: Count h, Orientation, Kinetic norm, Wilson mass, Squared *)
(* norm. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{35,35}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Scan[(WriteString[out,StringRiffle[Join[ToString /@ Take[#,2],format /@ Drop[#,2]],","],"\n"])&,rows];
Close[out];
Print[$Version," | ",Length[rows]," cases"];
