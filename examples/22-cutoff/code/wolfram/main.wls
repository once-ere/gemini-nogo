(* E22. Short-distance sensitivity. *)
(* What changes when we include faster waves? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* Set cutoff y=k/4, spectral strength 1/pi, Gaussian width one and response frequency one. *)
(* Take the long-duration limit for sudden switching. *)
(* The raw response includes powers five, three and one of the cutoff. Removing those terms *)
(* isolates a finite remainder. Loss of visibility is a separate calculation. *)
rows=Table[
    y=k/4;
    raw=If[k==0,0,NIntegrate[u^6/(1+u^2),{u,0,y},WorkingPrecision->36,PrecisionGoal->23]];
    smooth=GammaRegularized[3,0,y^2];
    {y,raw,raw-y^5/5+y^3/3-y,y^4/(4 Pi),smooth},{k,0,32}];
(* The Gaussian exponent is the normalized lower incomplete gamma function at shape 3 and *)
(* argument cutoff squared. It saturates at one. *)
If[Dimensions[rows]=!={33,5} || !MatrixQ[rows,NumericQ],Exit[1]];
(* CSV order after example and k: Cutoff, Raw response, Remainder, Sudden loss, Smooth *)
(* loss. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"22,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E22 | ",Length[rows]," cases"];
