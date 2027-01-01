(* Definitions and notation for example 1 *)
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
(* Dust and radiation. Dust means freely falling matter with negligible pressure. *)
(* Radiation has pressure equal to one third of its energy density. A_dust and *)
(* B_rad are positive lengths fixed by the conserved amount of dust and *)
(* radiation. B_rad squared is proportional to radiation density times the fourth *)
(* power of size. *)
(* Clocks and size. a is the scale factor, the length of one unit on the spatial *)
(* map. A comoving observer stays at fixed map coordinates. Proper time t is that *)
(* observer's clock reading. Conformal time eta obeys dt = a d(eta) when light *)
(* speed is one. A prime on a means derivative with respect to eta. *)
(* Expansion and recollapse. a = A_dust (1 - cos(eta)) + B_rad sin(eta). Positive *)
(* slope means growth. The slope changes from positive to negative at maximum *)
(* size. atan is inverse tangent on the interval from minus pi/2 to pi/2. *)
(* Friedmann constraint. The residual is a'^2 + a^2 - 2 A_dust a - B_rad^2. The *)
(* gravity equation sets it to zero. A small computed value measures rounding *)
(* error. The two a = 0 rows are limiting values, outside the spacetime. *)
(* Reading the program. The constants dustLength and radiationLength (DUST *)
(* and RADIATION in Rust) are A_dust and B_rad. The angle phi equals *)
(* atan(A_dust/B_rad). A size or age function takes conformal time eta. The *)
(* age is proper time t. The slope is the derivative of a with respect to *)
(* eta. *)
(* CSV means comma-separated values. Read each row as example number, index k and *)
(* five measured or calculated values. The names in the equations above identify *)
(* physical quantities. The source below uses local variable names for *)
(* intermediate calculations. *)
(* E1. Expansion and recollapse *)
(* When does the universe stop growing? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
dustLength=3; radiationLength=4; phi=ArcTan[dustLength/radiationLength]; end=Pi+2 phi;
radius[eta_] := dustLength (1-Cos[eta])+radiationLength Sin[eta];
age[eta_] := dustLength (eta-Sin[eta])+radiationLength (1-Cos[eta]);
constraint = FullSimplify[radius'[eta]^2+radius[eta]^2-2 dustLength radius[eta]-radiationLength^2];
If[constraint =!= 0,Exit[1]];
(* A_dust=3 and B_rad=4 set the matter content. Divide the conformal lifetime pi + 2 atan(3/4) into *)
(* 64 steps, including both limiting endpoints. *)
(* The scale factor converts conformal intervals to proper time. Its integral gives the age *)
(* and its derivative changes sign at maximum size. *)
history=Table[With[{u=end k/64},
  {1,k,u,radius[u],radius'[u],age[u],
    constraint}],{k,0,64}];
rows=history;
(* Write a = A_dust + 5 sin(eta-atan(3/4)). At the midpoint the cosine vanishes, so the derivative *)
(* must be zero. *)
If[Dimensions[rows]!={65,7},Exit[2]];
(* CSV order after example and k: Conformal time, Size, Slope, Age, Residual. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{35,35}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Scan[(WriteString[out,StringRiffle[Join[ToString /@ Take[#,2],format /@ Drop[#,2]],","],"\n"])&,rows];
Close[out];
Print[$Version," | ",Length[rows]," cases"];
