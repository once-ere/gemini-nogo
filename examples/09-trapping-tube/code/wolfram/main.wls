(* E9. The moving boundary of the trapped spheres. *)
ClearAll["Global`*"];
rows=Table[
  x=k Pi/64; u=Sin[x]^2; f=Pi-2x+Sin[2x];
  slope=D[(1+2 Sin[z]^2) (Pi-2z+Sin[2z]),z]/.z->x;
  radial=2u (1+6u)+2 Sin[2x] f;
  {x,(1+2u) f,slope,radial,radial^2-slope^2},{k,0,32}];
If[Dimensions[rows]=!={33,5} || !MatrixQ[rows,NumericQ],Exit[1]];
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{35,35}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"9,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E9 | ",Length[rows]," cases"];
