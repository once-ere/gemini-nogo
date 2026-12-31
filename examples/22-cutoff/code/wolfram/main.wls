(* E22. Short-distance sensitivity. *)
ClearAll["Global`*"];
rows=Table[
    y=k/4;
    raw=If[k==0,0,NIntegrate[u^6/(1+u^2),{u,0,y},WorkingPrecision->36,PrecisionGoal->23]];
    smooth=GammaRegularized[3,0,y^2];
    {y,raw,raw-y^5/5+y^3/3-y,y^4/(4 Pi),smooth},{k,0,32}];
If[Dimensions[rows]=!={33,5} || !MatrixQ[rows,NumericQ],Exit[1]];
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"22,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E22 | ",Length[rows]," cases"];
