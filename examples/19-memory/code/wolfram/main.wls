(* E19. Coherence can return. *)
(* Can an interference pattern partly return? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* Use elapsed time x=k/10 in inverse cutoff units. Set the force difference to one and *)
(* normalize the late contrast to one half. *)
(* The field spectrum fixes a time-dependent loss exponent. A negative slope of this *)
(* exponent lets the contrast rise even when the spectrum is positive. *)
rows=Table[
    t=k/10; f=Log[2](1-Re[(1-I t)^(-4)]);
    {t,f,Exp[-f],4 Log[2] Im[(1-I t)^(-5)],2^(-t)},{k,0,40}];
(* The fourth power comes from integrating frequency cubed with an exponential cutoff. *)
(* Differentiation brings in the fifth power. *)
If[Dimensions[rows]=!={41,5} || !MatrixQ[rows,NumericQ],Exit[1]];
(* CSV order after example and k: Time, Exponent, Visibility, Slope, Constant rate. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"19,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E19 | ",Length[rows]," cases"];
