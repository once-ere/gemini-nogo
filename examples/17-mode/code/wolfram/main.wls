(* Definitions and notation for example 17 *)
(* Notation and units. k counts rows from zero. An underscore attaches a *)
(* subscript. The entire name identifies the quantity. Neighboring factors *)
(* multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square *)
(* root. An equal sign states equality. A minus sign reverses a sign or *)
(* subtracts. A unit is the reference used to measure a quantity. *)
(* Angles and rates. pi is the ratio of circumference to diameter. A radian is an *)
(* angle subtending one radius of arc. cos and sin give horizontal and vertical *)
(* coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of *)
(* change and an integral adds contributions over an interval. exp uses base e, *)
(* about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan *)
(* and inverse sine asin give the principal angles. A subscript plus or minus *)
(* selects the named alternative. *)
(* Mode and vacuum. A mode is one independent wave pattern, modeled as an *)
(* oscillator. Its vacuum is the lowest energy state with zero excitations. *)
(* Occupation is the mean excitation count. One energy unit equals the energy of *)
(* one excitation. t_mode is physical time times the mode's angular frequency. *)
(* Source and pointer. The source is the system being measured. The pointer *)
(* stores the response. Each has two states. Pauli matrices X, Y and Z measure *)
(* signs along three axes. X swaps the states, Z changes the second sign, and Y *)
(* swaps the two amplitudes and multiplies the new first by -i and second by i, *)
(* where i^2 = -1. A positive X pointer has equal amplitudes in the Z basis. *)
(* Displacement. A branch means one source and pointer sign combination. One *)
(* branch drives the field while the other stays in vacuum. The complex *)
(* displacement is a coordinate of the driven wave in the plane of two oscillator *)
(* components. Its squared magnitude gives that branch's occupation. *)
(* Reading. The overlap is the magnitude of the inner product of the two possible *)
(* field states. It equals one when they coincide. The signal is the mean *)
(* negative Y reading of the pointer. A relative phase, or difference of wave *)
(* angles, can survive a return to vacuum. Interaction energy is stored in the *)
(* coupling between systems. *)
(* CSV means comma-separated values. Read each row as example number, index k and *)
(* five measured or calculated values. The names in the equations above identify *)
(* physical quantities. The source below uses local variable names for *)
(* intermediate calculations. *)
(* E17. A tidal oscillator writes a signal. *)
(* What information remains after the wave returns? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* Use a positive source, an X-polarized pointer and vacuum. Both couplings are 1/4. Sample *)
(* oscillator time t_mode=k pi/16. *)
(* Only one of the two equal pointer branches drives the mode. Its occupation contributes *)
(* with weight one half. A phase difference survives the closed orbit. *)
rows=Table[
    t=k Pi/16; a=(Exp[-I t]-1)/2; n=ComplexExpand[Abs[a]^2/2];
    v=Exp[-n]; ph=(t-Sin[t])/4;
    {t,n,ComplexExpand[Re[a]]/2,v,v Sin[ph]},{k,0,32}];
(* The phase (t_mode-sin(t_mode))/4 reaches pi/2 after one cycle. Then the signal is one even though *)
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
