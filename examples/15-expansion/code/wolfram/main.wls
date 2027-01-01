(* Definitions and notation for example 15 *)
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
(* Scale and rate. a is the ratio of present to initial size. H is its fractional *)
(* change per unit proper time t. L_clock is the reference length, also a time *)
(* when light speed is one. h_rate = L_clock H is dimensionless. The derivative *)
(* column uses time t/L_clock. *)
(* Classical sources. The scalar clock is a field whose changing value measures *)
(* time. Its strength s_clock and the radiation weight r_rad give D_source = *)
(* s_clock^2/a^6 + r_rad/a^4. The classical expanding solution is h_classical = *)
(* sqrt(D_source), the positive square root. *)
(* Trace anomaly. The classical massless Dirac field used here has zero stress *)
(* tensor trace, a signed sum of energy density and pressures. The quantum *)
(* average can have a curvature contribution. In this model its coefficient *)
(* alpha_trace gives h_rate^2 = D_source + alpha_trace h_rate^4. *)
(* Physical solution. Choose the root continuous at zero correction. Fixed-point *)
(* iteration repeatedly substitutes the previous estimate. The spatial Einstein *)
(* equation relates acceleration to pressure. The last column is 10^6 *)
(* (h_rate/h_classical - 1) in parts per million, abbreviated ppm. *)
(* Reading the program. The coefficient alpha is alpha_trace. A local d is *)
(* D_source. The variable x in the C, Rust and MATLAB calculations is h_rate *)
(* squared. Python h and Maple speed are h_rate itself. The slope is the *)
(* derivative of h_rate with respect to t/L_clock. *)
(* During export only, the table position starts at one. Subtracting one *)
(* recovers the zero-based row number k. *)
(* CSV means comma-separated values. Read each row as example number, index k and *)
(* five measured or calculated values. The names in the equations above identify *)
(* physical quantities. The source below uses local variable names for *)
(* intermediate calculations. *)
(* E15. Einstein evolution with the trace anomaly. *)
(* How large is the trace anomaly correction? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* Take scale a=1+k/8. The clock contributes 0.36/a^6 and radiation contributes 0.64/a^4. *)
(* Set alpha_trace=11/(48000 pi^2). *)
(* Choose the solution that approaches the classical rate when alpha_trace tends to zero. The *)
(* small relative correction is easier to read in parts per million. *)
rows=Table[
  a=1+k/8; alpha=11/(48000 Pi^2);
  st=9/(25 a^6); rad=16/(25 a^4); d=st+rad;
  h=Sqrt[(1-Sqrt[1-4 alpha d])/(2 alpha)];
  {a,h,-(3st+2rad)/(1-2 alpha h^2),Sqrt[d],10^6 (h/Sqrt[d]-1)},{k,0,32}];
(* Solve for h_rate squared on the branch near D_source. Differentiate before *)
(* converting the small relative shift to ppm. *)
If[Dimensions[rows]=!={33,5} || !MatrixQ[rows,NumericQ],Exit[1]];
(* CSV order after example and k: Scale a, Rate h_rate, Derivative, Classical rate, Increase. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"15,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E15 | ",Length[rows]," cases"];
