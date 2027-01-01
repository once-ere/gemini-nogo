(* Definitions and notation for example 10 *)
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
(* Geodesic edge. An edge joins two points along a locally straight spatial path. *)
(* chi is its endpoint angle. With central length L_dust = 1 and density *)
(* parameter s_dust = 2, integrating radial distance per angle gives d_edge = 8 *)
(* chi - 3 sin(2 chi). j_edge = floor(k/2) + 1 counts distances. floor rounds *)
(* down. *)
(* Dirac matrix. A spinor is a column of amplitudes transformed by rotations. In *)
(* axes carried parallel along the edge, gamma_n is the four-component derivative *)
(* matrix in its direction. I is the identity. The link between distinct sites *)
(* D_edge = (gamma_n - r_W I)/(2 d_edge) couples the two endpoints. The Wilson *)
(* coefficient r_W adds a scalar term. *)
(* Chirality. gamma_5 distinguishes the two handed parts of a spinor. Ordinary *)
(* chiral symmetry requires gamma_5 D_edge + D_edge gamma_5 = 0. The left side is *)
(* the anticommutator. It measures failure of this condition when nonzero. *)
(* Matrix sizes. The Frobenius norm is the square root of the sum of squared *)
(* absolute entries. It gives sqrt(1 + r_W^2)/d_edge for the link and 2 *)
(* abs(r_W)/d_edge for the anticommutator. sqrt means positive square root and *)
(* abs means absolute value. *)
(* Reading the program. In this calculation the link is one off-diagonal block *)
(* of the graph operator. A local x is chi, r is r_W and d is d_edge. The two *)
(* choices of matrix ordering exchange which pair of components is adjacent. *)
(* This leaves both sums of squared entries unchanged. *)
(* During export only, the table position starts at one. Subtracting one *)
(* recovers the zero-based row number k. *)
(* CSV means comma-separated values. Read each row as example number, index k and *)
(* five measured or calculated values. The names in the equations above identify *)
(* physical quantities. The source below uses local variable names for *)
(* intermediate calculations. *)
(* E10. Wilson term on an actual radial edge. *)
(* Does a Wilson link preserve ordinary chirality? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* Pair rows at the same angle chi=(floor(k/2)+1) pi/64. Even k turns the Wilson term off and *)
(* odd k turns it on. *)
(* Integrate the radial scale along the edge. The kinetic part anticommutes with the *)
(* chirality matrix while the Wilson part contributes a defect of 2r/d. *)
rows=Table[
  x=(Quotient[k,2]+1) Pi/64; r=Mod[k,2];
  d=Integrate[2(1+6 Sin[z]^2),{z,0,x}];
  g=KroneckerProduct[PauliMatrix[1],IdentityMatrix[2]];
  chir=KroneckerProduct[PauliMatrix[3],IdentityMatrix[2]];
  link=(g-r IdentityMatrix[4])/(2d); anti=chir.link+link.chir;
  {x,r,d,Norm[link,"Frobenius"],Norm[anti,"Frobenius"]},{k,0,31}];
(* A matrix entry contributes its squared magnitude to the Frobenius norm. Pair the same *)
(* distance at r=0 and r=1 to isolate the Wilson effect. *)
If[Dimensions[rows]=!={32,5} || !MatrixQ[rows,NumericQ],Exit[1]];
(* CSV order after example and k: Angle chi, Coefficient r_W, Distance d_edge, Link norm, Chiral *)
(* defect. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{35,35}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
(* List positions start at one. The published sample number k starts at zero. *)
Do[WriteString[out,"10,",ToString[k],",",StringRiffle[format /@ rows[[k+1]],","],"\n"],{k,0,Length[rows]-1}];
Close[out];
Print[$Version," | E10 | ",Length[rows]," cases"];
