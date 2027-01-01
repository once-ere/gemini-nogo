(* E13. A control that violates energy conservation. *)
(* Where does the energy balance fail? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* Start in the positive X state at time zero. Use clock interval k/16, base energy 2 and *)
(* mixing strengths zero and 0.25. *)
(* The dephasing rule removes X polarization. Only the mixed Hamiltonian assigns energy to *)
(* it, so its mean energy falls without a compensating source. *)
rows=Table[
  t=k/16; rho={{1,Exp[-2t]},{Exp[-2t],1}}/2;
  h=2 IdentityMatrix[2]+PauliMatrix[1]/4; z=PauliMatrix[3]/2;
  com[u_,v_]:=u.v-v.u; energy=Tr[h.rho];
  {t,Tr[2rho],energy,-2Tr[h.com[z,com[z,rho]]],9/4-energy},{k,0,24}];
(* With mixing, the initial energy is 2.25. The last column must grow from zero even when *)
(* the implementation is correct. *)
If[Dimensions[rows]=!={25,5} || !MatrixQ[rows,NumericQ],Exit[1]];
(* CSV order after example and k: Interval, Control, Mixed energy, Rate, Deficit. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"13,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E13 | ",Length[rows]," cases"];
