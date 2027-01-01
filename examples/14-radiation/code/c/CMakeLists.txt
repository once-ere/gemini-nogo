cmake_minimum_required(VERSION 3.20)
project(clock_radiation LANGUAGES C)
# Use upstream Clang to match the Ubuntu WSL2 verification environment.
if(NOT CMAKE_C_COMPILER_ID STREQUAL "Clang")
  message(FATAL_ERROR "Choose upstream Clang with -DCMAKE_C_COMPILER=clang")
endif()
add_executable(radiation main.c)
set_target_properties(radiation PROPERTIES C_STANDARD 17 C_STANDARD_REQUIRED ON C_EXTENSIONS OFF)
target_compile_options(radiation PRIVATE -Wall -Wextra -Wpedantic -Werror)
# The C math functions on Linux require libm at link time.
target_link_libraries(radiation PRIVATE m)
# CTest checks that the executable completes. Compare its CSV separately to test every number.
enable_testing()
add_test(NAME run_radiation COMMAND radiation)
