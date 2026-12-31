(* E4. Spinor evolution over one circuit *)
ClearAll["Global`*"];
level[n_,s_] := s (-1)^n (n+3/2);
transfer=Table[Module[{m=2 Quotient[k,16],l=level[Mod[k,8],(-1)^Quotient[k,8]],h,u},
  h={{m,l},{l,-m}};
  u=MatrixExp[-I Pi h];
  {4,k,Max[Eigenvalues[h]],Re[u[[1,1]]],Im[u[[1,1]]],Im[u[[2,1]]],Abs[u[[2,1]]]^2}],{k,0,31}];
rows=transfer;
If[Dimensions[rows]!={32,7},Exit[2]];
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{35,35}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Scan[(WriteString[out,StringRiffle[Join[ToString /@ Take[#,2],format /@ Drop[#,2]],","],"\n"])&,rows];
Close[out];
Print[$Version," | ",Length[rows]," cases"];
