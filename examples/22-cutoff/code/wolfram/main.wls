(* Definitions and notation for example 22 *)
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
(* Cutoff. Lambda_cut is the maximum angular frequency included. A point *)
(* quadrupole idealizes a directional mass moment with no spatial extent. Its *)
(* coupling weight per frequency here is J_spec(omega) = omega^5/pi below the *)
(* cutoff. The positive frequency argument of the response on the imaginary axis *)
(* is set to one. *)
(* Response. Integrate omega^6/(1 + omega^2) from zero to Lambda_cut. The raw *)
(* column uses this normalization. Subtract Lambda_cut^5/5 - Lambda_cut^3/3 + *)
(* Lambda_cut. These local terms correspond to responses involving only the *)
(* current value and derivatives of the applied force. The remaining value is *)
(* -atan(Lambda_cut), the negative inverse tangent. *)
(* Switching. An abrupt rectangular force has sharp ends. A Gaussian at elapsed *)
(* time t has the smooth bell shape exp(-t^2/2) in these units. For abrupt *)
(* switching take the long-time limit before increasing the cutoff. The abrupt *)
(* loss exponent is Lambda_cut^4/(4 pi). *)
(* Visibility. A loss exponent chi_loss leaves a fraction exp(-chi_loss) of the *)
(* original interference. The smooth exponent tends to one, while the abrupt one *)
(* grows as the fourth power of cutoff. Removing terms from the response does not *)
(* remove this physical loss of contrast. *)
(* CSV means comma-separated values. Read each row as example number, index k and *)
(* five measured or calculated values. The names in the equations above identify *)
(* physical quantities. The source below uses local variable names for *)
(* intermediate calculations. *)
(* E22. Short-distance sensitivity. *)
(* What changes when we include faster waves? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* Set cutoff Lambda_cut=k/4, spectral strength 1/pi, Gaussian width one and response frequency one. *)
(* Take the long-duration limit for sudden switching. *)
(* The raw response includes powers five, three and one of the cutoff. Removing those terms *)
(* isolates a finite remainder. Loss of visibility is a separate calculation. *)
rows=Table[
    y=k/4;
    raw=If[k==0,0,NIntegrate[u^6/(1+u^2),{u,0,y},WorkingPrecision->36,PrecisionGoal->23]];
    smooth=GammaRegularized[3,0,y^2];
    {y,raw,raw-y^5/5+y^3/3-y,y^4/(4 Pi),smooth},{k,0,32}];
(* The Gaussian exponent is the normalized lower incomplete gamma function at shape 3 and *)
(* argument cutoff squared. It saturates at one. *)
If[Dimensions[rows]=!={33,5} || !MatrixQ[rows,NumericQ],Exit[1]];
(* CSV order after example and k: Cutoff, Raw response, Remainder, Sudden loss, Smooth *)
(* loss. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"22,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E22 | ",Length[rows]," cases"];
