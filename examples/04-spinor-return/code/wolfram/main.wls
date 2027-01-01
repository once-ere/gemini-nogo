(* Definitions and notation for example 4 *)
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
(* Components and modes. A spinor is a wave with components mixed by spin *)
(* rotations. The two entries here are coefficients in a chosen pair of basis *)
(* states. n labels a wave pattern. epsilon_spin is the sign relating spinors at *)
(* opposite representatives of one place. The signed spatial frequency is *)
(* lambda_n = epsilon_spin (-1)^n (n + 3/2). *)
(* Evolution. mu_mass is mass times the scale factor. The Hamiltonian is the *)
(* matrix that generates time evolution. Its diagonal is (mu_mass, -mu_mass) and *)
(* both other entries equal lambda_n. Its positive energy E_n is the square root *)
(* of lambda_n^2 + mu_mass^2. *)
(* Return. One circuit lasts pi in conformal time, the time light measures on the *)
(* unit map. U is the matrix that propagates the two coefficients. U11 and U21 *)
(* give the first and second final coefficients for input (1,0). With i^2 = -1 *)
(* they equal cos(pi E_n) - i mu_mass sin(pi E_n)/E_n and -i lambda_n sin(pi *)
(* E_n)/E_n. *)
(* Transfer weight. For a complex amplitude x + i y, squared magnitude is x^2 + *)
(* y^2. The two weights sum to one. The second weight depends on the choice of *)
(* basis. It does not count newly created particles. *)
(* CSV means comma-separated values. Read each row as example number, index k and *)
(* five measured or calculated values. The names in the equations above identify *)
(* physical quantities. The source below uses local variable names for *)
(* intermediate calculations. *)
(* E4. Spinor evolution over one circuit *)
(* How much of the spinor moves into its second component? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
level[n_,s_] := s (-1)^n (n+3/2);
(* Each group of eight rows scans n=0 through 7. The groups use (mass, sign) equal to *)
(* (0,+1), (0,-1), (2,+1) and (2,-1). *)
(* Evolve the first basis vector for pi conformal units. Squaring the magnitude of the *)
(* lower amplitude gives the transfer weight. *)
transfer=Table[Module[{m=2 Quotient[k,16],l=level[Mod[k,8],(-1)^Quotient[k,8]],h,u},
  h={{m,l},{l,-m}};
  u=MatrixExp[-I Pi h];
  {4,k,Max[Eigenvalues[h]],Re[u[[1,1]]],Im[u[[1,1]]],Im[u[[2,1]]],Abs[u[[2,1]]]^2}],{k,0,31}];
rows=transfer;
(* The Hamiltonian squares to energy squared times identity. This gives a sine term divided *)
(* by energy in the off-diagonal amplitude. *)
If[Dimensions[rows]!={32,7},Exit[2]];
(* CSV order after example and k: Energy, Real U11, Imaginary U11, Imaginary U21, Transfer. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{35,35}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Scan[(WriteString[out,StringRiffle[Join[ToString /@ Take[#,2],format /@ Drop[#,2]],","],"\n"])&,rows];
Close[out];
Print[$Version," | ",Length[rows]," cases"];
