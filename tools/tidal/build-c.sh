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
for spec in 17-mode:mode 18-instrument:instrument 19-memory:memory 20-exchange:exchange 21-distance:distance 22-cutoff:cutoff 23-pulse:pulse; do
  name=${spec%:*}
  target=${spec#*:}
  dest="build/tidal/$name"
  cmake -S "examples/$name/code/c" -B "$dest/cmake" -DCMAKE_C_COMPILER="$cc" -DCMAKE_BUILD_TYPE=Release
  cmake --build "$dest/cmake"
  # The test checks exit status. Save a separate numerical run for the high-precision checker.
  ctest --test-dir "$dest/cmake" --output-on-failure
  "$dest/cmake/$target" > "$dest/c.csv"
done
