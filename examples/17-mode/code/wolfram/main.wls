(* E17. A tidal oscillator writes a signal. *)
(* What information remains after the wave returns? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* Use a positive source, an X-polarized pointer and vacuum. Both couplings are 1/4. Sample *)
(* oscillator time t=k pi/16. *)
(* Only one of the two equal pointer branches drives the mode. Its occupation contributes *)
(* with weight one half. A phase difference survives the closed orbit. *)
rows=Table[
    t=k Pi/16; a=(Exp[-I t]-1)/2; n=ComplexExpand[Abs[a]^2/2];
    v=Exp[-n]; ph=(t-Sin[t])/4;
    {t,n,ComplexExpand[Re[a]]/2,v,v Sin[ph]},{k,0,32}];
(* The phase (t-sin(t))/4 reaches pi/2 after one cycle. Then the signal is one even though *)
(* the field energy is zero. *)
If[Dimensions[rows]=!={33,5} || !MatrixQ[rows,NumericQ],Exit[1]];
(* CSV order after example and k: Time, Occupation, Interaction, Overlap, Signal. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"17,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E17 | ",Length[rows]," cases"];
