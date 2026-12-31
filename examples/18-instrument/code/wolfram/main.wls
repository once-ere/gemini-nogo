(* E18. Reading and disturbing a source. *)
ClearAll["Global`*"];
rows=Table[
    g=k/128; angle=Pi g; m=Sin[2 angle];
    ka=(Cos[angle]+Sin[angle])/Sqrt[2];
    kb=(Cos[angle]-Sin[angle])/Sqrt[2];
    p=(4 ka^2+kb^2)/5;
    {g,m,p,(4 ka^2-kb^2)/(5p),8 ka kb/5},{k,0,32}];
If[Dimensions[rows]=!={33,5} || !MatrixQ[rows,NumericQ],Exit[1]];
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"18,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E18 | ",Length[rows]," cases"];
