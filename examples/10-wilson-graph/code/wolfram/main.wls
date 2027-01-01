(* E10. Wilson term on an actual radial edge. *)
(* Does a Wilson link preserve ordinary chirality? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* Pair rows at the same angle x=(floor(k/2)+1) pi/64. Even k turns the Wilson term off and *)
(* odd k turns it on. *)
(* Integrate the radial scale along the edge. The kinetic part anticommutes with the *)
(* chirality matrix while the Wilson part contributes a defect of 2r/d. *)
rows=Table[
  x=(Quotient[k,2]+1) Pi/64; r=Mod[k,2];
  d=Integrate[2(1+6 Sin[z]^2),{z,0,x}];
  g=KroneckerProduct[PauliMatrix[1],IdentityMatrix[2]];
  chir=KroneckerProduct[PauliMatrix[3],IdentityMatrix[2]];
  link=(g-r IdentityMatrix[4])/(2d); anti=chir.link+link.chir;
  {x,r,d,Norm[link,"Frobenius"],Norm[anti,"Frobenius"]},{k,0,31}];
(* A matrix entry contributes its squared magnitude to the Frobenius norm. Pair the same *)
(* distance at r=0 and r=1 to isolate the Wilson effect. *)
If[Dimensions[rows]=!={32,5} || !MatrixQ[rows,NumericQ],Exit[1]];
(* CSV order after example and k: Angle x, Coefficient r, Distance d, Link norm, Chiral *)
(* defect. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{35,35}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"10,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E10 | ",Length[rows]," cases"];
