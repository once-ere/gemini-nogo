(* E16. Residual visibility at late times. *)
(* How much interference survives unlimited expansion? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* Step through inverse scale z=1-k/32 with clock parameter 0.6. Repeat the integral for *)
(* radiation strengths 0.16, 0.64 and 2.56. *)
(* Integrate from z to one so the infinite future becomes a regular endpoint at zero. *)
(* Exponentiating minus twice the clock interval gives the remaining contrast. *)
rows=Table[
  z=1-k/32;
  elapsed[r_]:=If[z==1,0,NIntegrate[
    (3/5) Sqrt[(1+Sqrt[1-11 y^4 (r+9 y^2/25)/(12000 Pi^2)])/(2 (r+9 y^2/25))],
    {y,z,1},WorkingPrecision->34,AccuracyGoal->22,PrecisionGoal->22]];
  t=elapsed[16/25];
  {z,t,Exp[-2 elapsed[4/25]],Exp[-2 t],Exp[-2 elapsed[64/25]]},{k,0,32}];
(* Factoring out the fourth power of inverse scale prevents a spurious zero divided by zero *)
(* in the late-time integrand. *)
If[Dimensions[rows]=!={33,5} || !MatrixQ[rows,NumericQ],Exit[1]];
(* CSV order after example and k: Inverse scale, Clock interval, Low radiation, Central *)
(* case, High radiation. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"16,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E16 | ",Length[rows]," cases"];
