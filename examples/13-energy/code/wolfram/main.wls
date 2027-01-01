(* Definitions and notation for example 13 *)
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
(* Operators. I leaves the two components unchanged. Pauli matrix X swaps them *)
(* and Z reverses the sign of the second. q_flavor = Z/2 assigns the two phase *)
(* charges. Applying a matrix to its eigenstate multiplies that state by a *)
(* number. The initial positive X eigenstate is an equal sum of both components. *)
(* Energy. The Hamiltonian H_energy generates time evolution and represents *)
(* energy. H_energy = 2 I is the control. Adding X/4 mixes the two flavors. The *)
(* mean energy is the average predicted over repeated preparations. *)
(* Phase loss. u_clock is elapsed scalar time. gamma_loss is the dephasing rate. *)
(* X polarization, the mean sign of an X reading, decays as V = exp(-gamma_loss *)
(* u_clock). The density matrix stores the state. It commutes with the *)
(* Hamiltonian here, meaning either order of multiplication gives the same *)
(* result. *)
(* Deficit. The mixed mean energy is 2 + V/4. Its slope is -gamma_loss V/4 and *)
(* the deficit is (1 - V)/4. Energy conservation would require another system to *)
(* gain this amount. The unchanged clock supplies no such term. *)
(* Reading the program. The local t or tau is u_clock. H or h includes mixing *)
(* and Q or z is q_flavor. In matrix calculations rho is the two-state density *)
(* matrix. A variable off gives one off-diagonal entry, V/2. The deficit *)
(* subtracts the current mixed energy from its initial value 2.25. *)
(* During export only, the table position starts at one. Subtracting one *)
(* recovers the zero-based row number k. *)
(* CSV means comma-separated values. Read each row as example number, index k and *)
(* five measured or calculated values. The names in the equations above identify *)
(* physical quantities. The source below uses local variable names for *)
(* intermediate calculations. *)
(* E13. A control that violates energy conservation. *)
(* Where does the energy balance fail? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* Start in the positive X state at time zero. Use clock interval k/16, base energy 2 and *)
(* mixing strengths zero and 0.25. *)
(* The dephasing rule removes X polarization. Only the mixed Hamiltonian assigns energy to *)
(* it, so its mean energy falls without a compensating source. *)
rows=Table[
  t=k/16; rho={{1,Exp[-2t]},{Exp[-2t],1}}/2;
  h=2 IdentityMatrix[2]+PauliMatrix[1]/4; z=PauliMatrix[3]/2;
  com[u_,v_]:=u.v-v.u; energy=Tr[h.rho];
  {t,Tr[2rho],energy,-2Tr[h.com[z,com[z,rho]]],9/4-energy},{k,0,24}];
(* With mixing, the initial energy is 2.25. The last column must grow from zero even when *)
(* the implementation is correct. *)
If[Dimensions[rows]=!={25,5} || !MatrixQ[rows,NumericQ],Exit[1]];
(* CSV order after example and k: Interval, Control, Mixed energy, Rate, Deficit. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
(* List positions start at one. The published sample number k starts at zero. *)
Do[WriteString[out,"13,",ToString[k],",",StringRiffle[format /@ rows[[k+1]],","],"\n"],{k,0,Length[rows]-1}];
Close[out];
Print[$Version," | E13 | ",Length[rows]," cases"];
