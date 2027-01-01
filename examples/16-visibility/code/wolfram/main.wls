(* Definitions and notation for example 16 *)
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
(* Scale and time. a is size relative to the start. z_inv = 1/a is the inverse *)
(* scale. The plotted horizontal coordinate is 1 - z_inv. A scalar clock is a *)
(* physical field whose value labels time. Its reading changes more slowly per *)
(* unit proper time as the universe expands. *)
(* Expansion law. s_clock controls the clock energy, r_rad gives radiation *)
(* strength and alpha_trace weights the quantum correction to the stress tensor *)
(* trace. The dimensionless expansion rate h_rate is the smaller positive *)
(* solution of h_rate^2 = s_clock^2/a^6 + r_rad/a^4 + alpha_trace h_rate^4. *)
(* Elapsed clock reading. u_clock is the integral of s_clock/(a^4 h_rate) from *)
(* size one to the final size. Equivalently integrate s_clock z_inv^2/h_rate from *)
(* the final inverse scale to one. For positive radiation the latter integrand *)
(* tends to s_clock/sqrt(r_rad) at zero. This limit explains why the reading can *)
(* stay finite. *)
(* Visibility. V = exp(-gamma_loss u_clock) is the remaining fraction of *)
(* interference contrast. gamma_loss is the rate of phase loss. The three columns *)
(* use different radiation strengths. Infinite proper time is represented only by *)
(* a limiting row. *)
(* Reading the program. The input z is z_inv and r is r_rad. The integration *)
(* variable is inverse scale. In C, x and w store the numerical integration *)
(* nodes and weights. A result called t or time is u_clock for r_rad = 0.64. It *)
(* is a scalar reading, distinct from proper time. *)
(* During export only, the table position starts at one. Subtracting one *)
(* recovers the zero-based row number k. *)
(* CSV means comma-separated values. Read each row as example number, index k and *)
(* five measured or calculated values. The names in the equations above identify *)
(* physical quantities. The source below uses local variable names for *)
(* intermediate calculations. *)
(* E16. Residual visibility at late times. *)
(* How much interference survives unlimited expansion? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* Step through inverse scale z_inv=1-k/32 with clock parameter 0.6. Repeat the integral for *)
(* radiation strengths 0.16, 0.64 and 2.56. *)
(* Integrate from z_inv to one so the infinite future becomes a regular endpoint at zero. *)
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
(* List positions start at one. The published sample number k starts at zero. *)
Do[WriteString[out,"16,",ToString[k],",",StringRiffle[format /@ rows[[k+1]],","],"\n"],{k,0,Length[rows]-1}];
Close[out];
Print[$Version," | E16 | ",Length[rows]," cases"];
