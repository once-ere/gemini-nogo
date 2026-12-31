(* E13. A control that violates energy conservation. *)
ClearAll["Global`*"];
rows=Table[
  t=k/16; rho={{1,Exp[-2t]},{Exp[-2t],1}}/2;
  h=2 IdentityMatrix[2]+PauliMatrix[1]/4; z=PauliMatrix[3]/2;
  com[u_,v_]:=u.v-v.u; energy=Tr[h.rho];
  {t,Tr[2rho],energy,-2Tr[h.com[z,com[z,rho]]],9/4-energy},{k,0,24}];
If[Dimensions[rows]=!={25,5} || !MatrixQ[rows,NumericQ],Exit[1]];
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"13,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E13 | ",Length[rows]," cases"];
