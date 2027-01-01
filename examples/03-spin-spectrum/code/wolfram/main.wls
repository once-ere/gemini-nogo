(* E3. Two spin structures *)
(* Which wave patterns survive the spatial identification? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
level[n_,s_] := s (-1)^n (n+3/2);
(* Pair consecutive rows at mode n=floor(k/2), from 0 to 7. The first member uses positive *)
(* gluing and the next uses negative gluing. *)
(* The gluing choice and the parity of n fix the sign of the spatial eigenvalue. Squaring *)
(* that value removes the sign in the energy. *)
spectrum=Table[With[{n=Quotient[k,2],s=(-1)^k},
  {3,k,n,s,level[n,s],(n+1)(n+2),Sqrt[level[n,s]^2+4]}],{k,0,15}];
rows=spectrum;
(* The two signs have the same absolute eigenvalue n+3/2 and multiplicity (n+1)(n+2). *)
If[Dimensions[rows]!={16,7},Exit[2]];
(* CSV order after example and k: Mode n, Gluing sign, Eigenvalue, Multiplicity, Energy. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{35,35}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Scan[(WriteString[out,StringRiffle[Join[ToString /@ Take[#,2],format /@ Drop[#,2]],","],"\n"])&,rows];
Close[out];
Print[$Version," | ",Length[rows]," cases"];
