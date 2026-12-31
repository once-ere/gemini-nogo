(* E21. How separation spoils a shared phase. *)
ClearAll["Global`*"];
rows=Table[
    x=k Pi/8;
    b=If[k==0,1,NIntegrate[5(1+6u^2+u^4) Cos[x u]/16,{u,0,1},
        WorkingPrecision->36,PrecisionGoal->24,AccuracyGoal->24]];
    {x,b,2^(-2(1+b)),2^(-2(1-b)),1-Abs[b]},{k,0,32}];
If[Dimensions[rows]=!={33,5} || !MatrixQ[rows,NumericQ],Exit[1]];
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"21,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E21 | ",Length[rows]," cases"];
