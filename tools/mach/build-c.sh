#!/bin/sh
# Run from the repository root in Ubuntu on WSL2.
set -eu
if [ -x build/llvm/runtime/usr/lib/llvm-20/bin/clang ]; then
  export LD_LIBRARY_PATH="$PWD/build/llvm/runtime/usr/lib/x86_64-linux-gnu${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
  cc="$PWD/build/llvm/runtime/usr/lib/llvm-20/bin/clang"
else
  cc="${CC:-clang}"
fi
"$cc" --version
cmake --version
for spec in 06-matter:matter 07-attraction:tides 08-trapped-spheres:trapped 09-trapping-tube:tube 10-wilson-graph:wilson; do
  name=${spec%:*}
  target=${spec#*:}
  dest="build/mach/$name"
  cmake -S "examples/$name/code/c" -B "$dest/cmake" -DCMAKE_C_COMPILER="$cc" -DCMAKE_BUILD_TYPE=Release
  cmake --build "$dest/cmake"
  ctest --test-dir "$dest/cmake" --output-on-failure
  "$dest/cmake/$target" > "$dest/c.csv"
done
