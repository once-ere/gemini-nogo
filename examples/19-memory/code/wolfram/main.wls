(* E19. Coherence can return. *)
ClearAll["Global`*"];
rows=Table[
    t=k/10; f=Log[2](1-Re[(1-I t)^(-4)]);
    {t,f,Exp[-f],4 Log[2] Im[(1-I t)^(-5)],2^(-t)},{k,0,40}];
If[Dimensions[rows]=!={41,5} || !MatrixQ[rows,NumericQ],Exit[1]];
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"19,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E19 | ",Length[rows]," cases"];
