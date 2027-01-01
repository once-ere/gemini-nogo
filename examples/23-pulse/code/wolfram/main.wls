(* Definitions and notation for example 23 *)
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
(* Pulse and spectrum. T_pulse is the Gaussian width in inverse frequency units. *)
(* Here t is elapsed time in the same units. The controlled force is A_pulse *)
(* exp(-t^2/(2 T_pulse^2)). A_pulse is its peak amplitude. J_spec(omega) = *)
(* omega^5 exp(-omega^2) weights coupling per angular frequency. The exponential *)
(* models the finite spatial extent of the devices. *)
(* Calibration. The source and pointer share a response profile. A two-body phase *)
(* is a wave angle multiplying the product of their two signs. Set it to pi/4 by *)
(* adjusting the peak, assuming no extra direct interaction. Calibration means *)
(* choosing that peak separately for each width. The ratio p_width = T_pulse^2/(1 *)
(* + T_pulse^2) runs from zero toward one. *)
(* Displacement and error. d_noise = pi A_pulse^2 T_pulse^2/(1 + T_pulse^2)^3 *)
(* measures how much information remains in the final field. A source eigenstate *)
(* has a definite input sign. Its error probability is (1 - exp(-4 d_noise))/2, *)
(* the chance of reading the other sign. *)
(* Energy and scale. The mean radiated energy is 15 sqrt(pi) d_noise divided by 4 *)
(* sqrt(1 + T_pulse^2). sqrt is the positive square root. The vertical axis is *)
(* logarithmic, so equal steps multiply values by the same factor. Infinite *)
(* Gaussian tails mean the pulse never stops exactly. *)
(* Reading the program. The variable t is the width T_pulse. The ratio p is *)
(* p_width. The value d, called chi in C and Wolfram, is d_noise. The amplitude *)
(* is A_pulse. When phase is computed before the amplitude, it is the phase for *)
(* unit amplitude. *)
(* During export only, the table position starts at one. Subtracting one *)
(* recovers the zero-based row number k. *)
(* CSV means comma-separated values. Read each row as example number, index k and *)
(* five measured or calculated values. The names in the equations above identify *)
(* physical quantities. The source below uses local variable names for *)
(* intermediate calculations. *)
(* E23. An increasingly accurate continuum detector. *)
(* Can slower pulses reduce both errors and radiation? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* Set width T_pulse=0.5+k/4. Use coincident detector profiles, a Gaussian envelope, unit *)
(* spectral strength and zero residual direct phase. *)
(* Adjust the amplitude at each width to keep the two-body angle at pi/4. The remaining *)
(* field displacement sets both the readout error and radiated energy. *)
rows=Table[
    t=1/2+k/4; p=t^2/(1+t^2);
    phase=Pi t (2p^3-5p^2+15p/4)/2;
    amp=Sqrt[Pi/(8phase)];
    chi=Pi amp^2 t^2/(1+t^2)^3;
    {t,amp,chi,(1-Exp[-4chi])/2,15 Sqrt[Pi] chi/(4 Sqrt[1+t^2])},{k,0,30}];
(* Writing p_width = T_pulse^2/(1+T_pulse^2) keeps the phase polynomial bounded. Fix the phase before *)
(* evaluating the error, otherwise weaker readings can look cheaper. *)
If[Dimensions[rows]=!={31,5} || !MatrixQ[rows,NumericQ],Exit[1]];
(* CSV order after example and k: Width T_pulse, Amplitude, Noise d_noise, Error chance, Energy. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
(* List positions start at one. The published sample number k starts at zero. *)
Do[WriteString[out,"23,",ToString[k],",",StringRiffle[format /@ rows[[k+1]],","],"\n"],{k,0,Length[rows]-1}];
Close[out];
Print[$Version," | E23 | ",Length[rows]," cases"];
