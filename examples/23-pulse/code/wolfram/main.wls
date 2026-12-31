(* E23. An increasingly accurate continuum detector. *)
ClearAll["Global`*"];
rows=Table[
    t=1/2+k/4; p=t^2/(1+t^2);
    phase=Pi t (2p^3-5p^2+15p/4)/2;
    amp=Sqrt[Pi/(8phase)];
    chi=Pi amp^2 t^2/(1+t^2)^3;
    {t,amp,chi,(1-Exp[-4chi])/2,15 Sqrt[Pi] chi/(4 Sqrt[1+t^2])},{k,0,30}];
If[Dimensions[rows]=!={31,5} || !MatrixQ[rows,NumericQ],Exit[1]];
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"23,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E23 | ",Length[rows]," cases"];
