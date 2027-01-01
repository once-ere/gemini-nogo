(* E23. An increasingly accurate continuum detector. *)
(* Can slower pulses reduce both errors and radiation? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* Set width T=0.5+k/4. Use coincident detector profiles, a Gaussian envelope, unit *)
(* spectral strength and zero residual direct phase. *)
(* Adjust the amplitude at each width to keep the two-body angle at pi/4. The remaining *)
(* field displacement sets both the readout error and radiated energy. *)
rows=Table[
    t=1/2+k/4; p=t^2/(1+t^2);
    phase=Pi t (2p^3-5p^2+15p/4)/2;
    amp=Sqrt[Pi/(8phase)];
    chi=Pi amp^2 t^2/(1+t^2)^3;
    {t,amp,chi,(1-Exp[-4chi])/2,15 Sqrt[Pi] chi/(4 Sqrt[1+t^2])},{k,0,30}];
(* Writing p = T^2/(1+T^2) keeps the phase polynomial bounded. Fix the phase before *)
(* evaluating the error, otherwise weaker readings can look cheaper. *)
If[Dimensions[rows]=!={31,5} || !MatrixQ[rows,NumericQ],Exit[1]];
(* CSV order after example and k: Width T, Amplitude, Noise d, Error chance, Energy. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"23,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E23 | ",Length[rows]," cases"];
