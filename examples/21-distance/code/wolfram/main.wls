(* E21. How separation spoils a shared phase. *)
(* Does separation reverse which pair is protected? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* Use parallel quadrupoles separated along the third axis. Sample separation in phase *)
(* units x=k pi/8 for one narrow band. *)
(* Average the direction-dependent cosine with the projected polarization weight. Normalize *)
(* the result to one at zero distance before computing the two visibilities. *)
rows=Table[
    x=k Pi/8;
    b=If[k==0,1,NIntegrate[5(1+6u^2+u^4) Cos[x u]/16,{u,0,1},
        WorkingPrecision->36,PrecisionGoal->24,AccuracyGoal->24]];
    {x,b,2^(-2(1+b)),2^(-2(1-b)),1-Abs[b]},{k,0,32}];
(* The even angular polynomial integrates to 16/5 on [0,1]. Its reciprocal normalizes the *)
(* cosine average to one at zero separation. *)
If[Dimensions[rows]=!={33,5} || !MatrixQ[rows,NumericQ],Exit[1]];
(* CSV order after example and k: Separation, Correlation, Matching, Opposite, Small *)
(* eigenvalue. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"21,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E21 | ",Length[rows]," cases"];
