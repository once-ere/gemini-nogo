#!/bin/sh
# Run from the repository root in Ubuntu on WSL2.
set -eu
# Use the project-local LLVM runtime when present. This leaves the Ubuntu system compiler unchanged.
if [ -x build/llvm/runtime/usr/lib/llvm-20/bin/clang ]; then
  export LD_LIBRARY_PATH="$PWD/build/llvm/runtime/usr/lib/x86_64-linux-gnu${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
  cc="$PWD/build/llvm/runtime/usr/lib/llvm-20/bin/clang"
else
  cc="${CC:-clang}"
fi
"$cc" --version
cmake --version
# Each pair maps an example folder to its CMake executable. Keep build artifacts outside the source tree.
for spec in 11-particle:particle 12-pairs:pairs 13-energy:energy 14-radiation:radiation 15-expansion:expansion 16-visibility:visibility; do
  name=${spec%:*}
  target=${spec#*:}
  dest="build/clock/$name"
  cmake -S "examples/$name/code/c" -B "$dest/cmake" -DCMAKE_C_COMPILER="$cc" -DCMAKE_BUILD_TYPE=Release
  cmake --build "$dest/cmake"
  # The test checks exit status. Save a separate numerical run for the high-precision checker.
  ctest --test-dir "$dest/cmake" --output-on-failure
  "$dest/cmake/$target" > "$dest/c.csv"
done
