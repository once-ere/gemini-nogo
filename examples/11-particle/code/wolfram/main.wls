(* E11. One fermion and a phase scan. *)
ClearAll["Global`*"];
rows=Table[
  t=k/20; v=Exp[-2t];
  rho={{1,v},{v,1}}/2; analyzer={1,Exp[I 2 Pi t]}/Sqrt[2];
  {t,v,ComplexExpand[Re[Conjugate[analyzer].rho.analyzer]],Tr[rho.rho],(1-v)/2},{k,0,40}];
If[Dimensions[rows]=!={41,5} || !MatrixQ[rows,NumericQ],Exit[1]];
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"11,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E11 | ",Length[rows]," cases"];
