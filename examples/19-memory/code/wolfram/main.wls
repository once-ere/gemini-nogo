(* Definitions and notation for example 19 *)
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
(* Continuum and spectrum. A continuum has a continuous range of angular *)
(* frequencies omega. The spectral density J_spec weights the squared coupling *)
(* per frequency interval. In cutoff units it is (ln(2)/6) omega^5 exp(-omega). *)
(* The cutoff sets the scale above which the exponential suppresses faster modes. *)
(* Loss exponent. x_time is time times the cutoff frequency. For a difference of *)
(* one between the two forces, chi_loss = ln(2) times [1 - Re((1 - i *)
(* x_time)^(-4))]. Here i^2 = -1 and Re takes the real part of a complex number. *)
(* ln is the natural logarithm. *)
(* Visibility. V = exp(-chi_loss) is interference contrast divided by its initial *)
(* value. Its rate of change equals minus V times the slope of chi_loss. A *)
(* negative slope raises contrast while a nonnegative exponent keeps contrast at *)
(* most one. *)
(* Memory. Earlier forces affect later motion of the same field modes. Partial *)
(* recovery of contrast can occur as their phases realign. The comparison model *)
(* forgets a fixed fraction in each equal time step and gives 2^(-x_time). *)
(* CSV means comma-separated values. Read each row as example number, index k and *)
(* five measured or calculated values. The names in the equations above identify *)
(* physical quantities. The source below uses local variable names for *)
(* intermediate calculations. *)
(* E19. Coherence can return. *)
(* Can an interference pattern partly return? *)
(* Run as a separate WolframScript process. The calculation starts with a clean Global *)
(* context. *)
ClearAll["Global`*"];
(* Use elapsed time x_time=k/10 in inverse cutoff units. Set the force difference to one and *)
(* normalize the late contrast to one half. *)
(* The field spectrum fixes a time-dependent loss exponent. A negative slope of this *)
(* exponent lets the contrast rise even when the spectrum is positive. *)
rows=Table[
    t=k/10; f=Log[2](1-Re[(1-I t)^(-4)]);
    {t,f,Exp[-f],4 Log[2] Im[(1-I t)^(-5)],2^(-t)},{k,0,40}];
(* The fourth power comes from integrating frequency cubed with an exponential cutoff. *)
(* Differentiation brings in the fifth power. *)
If[Dimensions[rows]=!={41,5} || !MatrixQ[rows,NumericQ],Exit[1]];
(* CSV order after example and k: Time, Exponent, Visibility, Slope, Constant rate. *)
(* Translate the Wolfram exponent marker to e so that other languages can read the exported *)
(* numbers. *)
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"19,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E19 | ",Length[rows]," cases"];
