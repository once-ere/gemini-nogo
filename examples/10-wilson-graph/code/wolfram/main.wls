(* E10. Wilson term on an actual radial edge. *)
ClearAll["Global`*"];
rows=Table[
  x=(Quotient[k,2]+1) Pi/64; r=Mod[k,2];
  d=Integrate[2(1+6 Sin[z]^2),{z,0,x}];
  g=KroneckerProduct[PauliMatrix[1],IdentityMatrix[2]];
  chir=KroneckerProduct[PauliMatrix[3],IdentityMatrix[2]];
  link=(g-r IdentityMatrix[4])/(2d); anti=chir.link+link.chir;
  {x,r,d,Norm[link,"Frobenius"],Norm[anti,"Frobenius"]},{k,0,31}];
If[Dimensions[rows]=!={32,5} || !MatrixQ[rows,NumericQ],Exit[1]];
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{35,35}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"10,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E10 | ",Length[rows]," cases"];
