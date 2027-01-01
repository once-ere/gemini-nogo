(* E4. Spinor evolution over one circuit *)
(* How much of the spinor moves into its second component? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
level[n_,s_] := s (-1)^n (n+3/2);
(* Each group of eight rows scans n=0 through 7. The groups use (mass, sign) equal to *)
(* (0,+1), (0,-1), (2,+1) and (2,-1). *)
(* Evolve the first basis vector for pi conformal units. Squaring the magnitude of the *)
(* lower amplitude gives the transfer weight. *)
transfer=Table[Module[{m=2 Quotient[k,16],l=level[Mod[k,8],(-1)^Quotient[k,8]],h,u},
  h={{m,l},{l,-m}};
  u=MatrixExp[-I Pi h];
  {4,k,Max[Eigenvalues[h]],Re[u[[1,1]]],Im[u[[1,1]]],Im[u[[2,1]]],Abs[u[[2,1]]]^2}],{k,0,31}];
rows=transfer;
(* The Hamiltonian squares to energy squared times identity. This gives a sine term divided *)
(* by energy in the off-diagonal amplitude. *)
If[Dimensions[rows]!={32,7},Exit[2]];
(* CSV order after example and k: Energy, Real U11, Imaginary U11, Imaginary U21, Transfer. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{35,35}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Scan[(WriteString[out,StringRiffle[Join[ToString /@ Take[#,2],format /@ Drop[#,2]],","],"\n"])&,rows];
Close[out];
Print[$Version," | ",Length[rows]," cases"];
