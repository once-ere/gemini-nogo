(* E17. A tidal oscillator writes a signal. *)
ClearAll["Global`*"];
rows=Table[
    t=k Pi/16; a=(Exp[-I t]-1)/2; n=ComplexExpand[Abs[a]^2/2];
    v=Exp[-n]; ph=(t-Sin[t])/4;
    {t,n,ComplexExpand[Re[a]]/2,v,v Sin[ph]},{k,0,32}];
If[Dimensions[rows]=!={33,5} || !MatrixQ[rows,NumericQ],Exit[1]];
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"17,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E17 | ",Length[rows]," cases"];
