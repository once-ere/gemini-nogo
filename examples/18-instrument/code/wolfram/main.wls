(* E18. Reading and disturbing a source. *)
(* What does a sharper reading cost the source? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* Set source coupling to 1/4 and pointer coupling to k/128. The initial source *)
(* probabilities are 0.8 and 0.2. *)
(* Weight the two likelihoods by the initial probabilities. Normalize the selected state by *)
(* the chance of that reading. Ignoring the result instead averages both branches. *)
rows=Table[
    g=k/128; angle=Pi g; m=Sin[2 angle];
    ka=(Cos[angle]+Sin[angle])/Sqrt[2];
    kb=(Cos[angle]-Sin[angle])/Sqrt[2];
    p=(4 ka^2+kb^2)/5;
    {g,m,p,(4 ka^2-kb^2)/(5p),8 ka kb/5},{k,0,32}];
(* The initial mean Z is 0.8-0.2 = 0.6. For strength m the plus chance is (1+0.6m)/2 and *)
(* the selected Z is (0.6+m)/(1+0.6m). *)
If[Dimensions[rows]=!={33,5} || !MatrixQ[rows,NumericQ],Exit[1]];
(* CSV order after example and k: Coupling, Strength, Plus chance, Selected Z, Average X. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"18,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E18 | ",Length[rows]," cases"];
