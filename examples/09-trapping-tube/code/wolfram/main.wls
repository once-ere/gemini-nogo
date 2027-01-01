(* E9. The moving boundary of the trapped spheres. *)
(* Which points lie on the physical trapping boundary? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* Set L=1 and s=2. Sample material angles x=k pi/64. Apply the open time window 0 < time < *)
(* pi before interpreting the metric. *)
(* Differentiate the crossing time with respect to shell angle. Compare its squared slope *)
(* with the squared radial scale to determine the causal character. *)
rows=Table[
  x=k Pi/64; u=Sin[x]^2; f=Pi-2x+Sin[2x];
  slope=D[(1+2 Sin[z]^2) (Pi-2z+Sin[2z]),z]/.z->x;
  radial=2u (1+6u)+2 Sin[2x] f;
  {x,(1+2u) f,slope,radial,radial^2-slope^2},{k,0,32}];
(* Keep the formal crossings in the CSV so the domain cut is visible. Only k=27 through 31 *)
(* have 0 < time < pi away from the limiting endpoints. *)
If[Dimensions[rows]=!={33,5} || !MatrixQ[rows,NumericQ],Exit[1]];
(* CSV order after example and k: Angle x, Time, Slope, Radial scale, Difference. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{35,35}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"9,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E9 | ",Length[rows]," cases"];
