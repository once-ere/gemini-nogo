(* Definitions and notation for example 8 *)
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
(* Shell clock. Dust is freely falling pressureless matter. Its composition *)
(* fraction u_dust = sin(chi)^2 labels a shell at angle chi. L_dust sets the *)
(* length unit and s_dust sets the profile. S = L_dust (1 + s_dust u_dust). asin *)
(* gives the principal inverse sine. *)
(* Areal radius. eta_shell is the phase relative to maximum size. Dust clock time *)
(* is t = S (eta_shell + sin(eta_shell)). A sphere of area 4 pi R^2 has R = S *)
(* sin(chi) (1 + cos(eta_shell)). The shell speed is dR/dt = -sin(chi) *)
(* tan(eta_shell/2). *)
(* Null expansions. Null means moving at light speed. Each expansion is *)
(* fractional area change per unit advance of a light front, normalized to unit *)
(* dust time at emission. theta_plus and theta_minus equal 2 (dR/dt plus or minus *)
(* cos(chi))/R. Plus goes away from the center, minus toward it. *)
(* Trapped or marginal. A future trapped sphere has both expansions negative. If *)
(* the outward one is zero and the inward one negative, the sphere is marginal. *)
(* Tiny computed values near zero require a mathematical sign check. This local *)
(* test alone does not locate a global event horizon. *)
(* CSV means comma-separated values. Read each row as example number, index k and *)
(* five measured or calculated values. The names in the equations above identify *)
(* physical quantities. The source below uses local variable names for *)
(* intermediate calculations. *)
(* E8. Both light fronts on a sphere. *)
(* When are both future light fronts shrinking? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* On the shell u_dust=0.96, use L_dust=1 and s_dust=2. The phase is (k-13) asin(0.2)/5, centered on the *)
(* moment of rest. *)
(* The null expansions compare the shell speed with opposite light directions. Classify a *)
(* future trapped sphere only when both rates are negative. *)
rows=Table[
  e=(k-13) ArcSin[1/5]/5; a=Sqrt[24/25]; t=73/25 (e+Sin[e]);
  radius=73/25 a (1+Cos[e]); v=-a Tan[e/2];
  {e,t,radius,2(v+1/5)/radius,2(v-1/5)/radius},{k,0,26}];
(* The term 0.2 is sqrt(1-u_dust). It enters the two expansions with opposite signs. At k=23 it *)
(* cancels the inward motion. *)
If[Dimensions[rows]=!={27,5} || !MatrixQ[rows,NumericQ],Exit[1]];
(* CSV order after example and k: Phase, Time, Radius, Outward rate, Inward rate. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{35,35}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"8,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E8 | ",Length[rows]," cases"];
