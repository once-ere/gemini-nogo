(* E20. A noncommuting matter interaction. *)
ClearAll["Global`*"];
(* The parity basis is |e,0>, |g,1>, |e,2>, ... . *)
mix=Normal[SparseArray[{Band[{1,2}]->Sqrt[Range[31]]/5,
                         Band[{2,1}]->Sqrt[Range[31]]/5},{32,32}]];
h=mix+DiagonalMatrix[Table[j+If[EvenQ[j],6/5,0],{j,0,31}]];
step=MatrixExp[N[-I h/4,42]];
rows=Table[
    t=k/4; v=MatrixPower[step,k].UnitVector[32,1];
    probs=Abs[v]^2;
    {t,Total[probs[[2;;-1;;2]]],4 Sin[t/Sqrt[20]]^2/5,
     Range[0,31].probs,Re[Conjugate[v].mix.v]},{k,0,24}];
If[Dimensions[rows]=!={25,5} || !MatrixQ[rows,NumericQ],Exit[1]];
format[x_] := StringReplace[ToString[InputForm[N[Chop[N[x,{30,30}],10^-24],MachinePrecision]]],"*^"->"e"];
out=OpenWrite["wolfram.csv"];
Do[WriteString[out,"20,",ToString[k-1],",",StringRiffle[format /@ rows[[k]],","],"\n"],{k,1,Length[rows]}];
Close[out];
Print[$Version," | E20 | ",Length[rows]," cases"];
