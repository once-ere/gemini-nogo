(* Definitions and notation for example 5 *)
(* Notation and units. k counts rows from zero. An underscore attaches a *)
(* descriptive subscript. In printed math eta, chi, phi, gamma, lambda, omega, *)
(* mu, theta, alpha, epsilon and delta appear as Greek letters. Neighbors *)
(* multiply, / divides, ^ raises to a power and sqrt takes a nonnegative square *)
(* root. *)
(* Angles and rates. pi is the ratio of circumference to diameter. A radian is an *)
(* angle subtending one radius of arc. cos and sin give horizontal and vertical *)
(* coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of *)
(* change and an integral adds contributions over an interval. exp uses base e, *)
(* about 2.71828. ln reverses exp. *)
(* Grid and momenta. A lattice is a regular grid. Here four Euclidean directions *)
(* have positive squared lengths. Momentum angles u_grid run around a circle in *)
(* each direction. A binary digit of k selects 0 or pi. The count h_corner is the *)
(* number of pi choices. *)
(* Kinetic term. A centered difference estimates a derivative from its two *)
(* neighbors. On a wave it supplies a factor proportional to sin(u_grid). The *)
(* table calls the sum of the four squared sines the kinetic norm. It is a *)
(* squared length. It vanishes at all 16 corners. *)
(* Zeros and doubling. A zero mode is a nonzero wave on which the massless *)
(* operator gives zero. Extra low-energy patterns near distinct zeros are called *)
(* doublers. The orientation (-1)^h_corner is the sign of the product of the four *)
(* slopes of sine. It counts reversed directions. *)
(* Wilson term. W is a momentum-dependent mass, the sum of 1 - cos(u_grid). At a *)
(* corner W = 2 h_corner. For Dirac matrix D_grid, D_grid dagger times D_grid *)
(* equals the kinetic column plus W^2, with the sum multiplying the identity *)
(* matrix. Dagger means transpose and complex conjugation. Only the origin keeps *)
(* zero mass. *)
(* CSV means comma-separated values. Read each row as example number, index k and *)
(* five measured or calculated values. The names in the equations above identify *)
(* physical quantities. The source below uses local variable names for *)
(* intermediate calculations. *)
(* E5. Lattice doubling and the Wilson term *)
(* Why does a lattice give extra zero modes? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* Read k as four binary digits. Each zero selects angle 0 and each one selects pi in a *)
(* flat Euclidean momentum direction. *)
(* The sine vanishes at both ends of each direction. The Wilson term adds two units of mass *)
(* for each pi component, lifting every corner except the origin. *)
corners=Table[Module[{angles=Pi IntegerDigits[k,2,4],w,kin},
  w=Total[1-Cos[angles]]; kin=Total[Sin[angles]^2];
  {5,k,Total[angles]/Pi,Times@@Cos[angles],kin,w,kin+w^2}],{k,0,15}];
rows=corners;
(* The number of set bits gives the Wilson mass divided by two. Flipping a bit reverses the *)
(* orientation. *)
If[Dimensions[rows]!={16,7},Exit[2]];
(* CSV order after example and k: Count h_corner, Orientation, Kinetic norm, Wilson mass, Squared *)
(* norm. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{35,35}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Scan[(WriteString[out,StringRiffle[Join[ToString /@ Take[#,2],format /@ Drop[#,2]],","],"\n"])&,rows];
Close[out];
Print[$Version," | ",Length[rows]," cases"];
