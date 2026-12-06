cmake_minimum_required(VERSION 3.24)

project(
textmatch 
LANGUAGES CXX
DESCRIPTION "Python library written in C++ with multiple fuzzy matching algorithms."
VERSION "0.1.0"
)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)

include(FetchContent)

find_package(Python 3.11 COMPONENTS Interpreter Development.Module REQUIRED)

FetchContent_Declare(
    nanobind
    GIT_REPOSITORY https://github.com/wjakob/nanobind.git
    GIT_TAG "v3.1.0"
    GIT_SHALLOW TRUE
)
FetchContent_MakeAvailable(nanobind)
# RapidFuzzy
FetchContent_Declare(rapidfuzz
  GIT_REPOSITORY https://github.com/rapidfuzz/rapidfuzz-cpp.git
  GIT_TAG "v3.3.5" # lastest release
  )
FetchContent_MakeAvailable(rapidfuzz)

# C++ library core
add_library(textmatch_core STATIC
    cpp/src/textmatch.cpp
)
target_include_directories(textmatch_core PUBLIC
    ${CMAKE_CURRENT_SOURCE_DIR}/cpp/include
)
set_target_properties(textmatch_core PROPERTIES
    POSITION_INDEPENDENT_CODE ON
)

# Python module
nanobind_add_module(_native
    cpp/src/bindings.cpp
)
target_link_libraries(_native PRIVATE textmatch_core)
target_link_libraries(_native PRIVATE rapidfuzz::rapidfuzz)

set(STUB_OUTPUT_DIR "${CMAKE_CURRENT_BINARY_DIR}/stubs")
file(MAKE_DIRECTORY "${STUB_OUTPUT_DIR}")

nanobind_add_stub(
    _native_stub
    MODULE _native
    OUTPUT "${STUB_OUTPUT_DIR}/_native.pyi"
    PYTHON_PATH "${CMAKE_CURRENT_BINARY_DIR}/$<CONFIG>/python/textmatch"
    DEPENDS _native
)

file(
    GENERATE
    OUTPUT "${STUB_OUTPUT_DIR}/__init__.pyi"
    CONTENT "from ._native import *\n"
)

set_target_properties(_native PROPERTIES
    LIBRARY_OUTPUT_DIRECTORY
        "${CMAKE_CURRENT_BINARY_DIR}/$<CONFIG>/python/textmatch"
    RUNTIME_OUTPUT_DIRECTORY
        "${CMAKE_CURRENT_BINARY_DIR}/$<CONFIG>/python/textmatch"
)

# Install targets and stubs
install(
    TARGETS _native
    LIBRARY DESTINATION textmatch
    RUNTIME DESTINATION textmatch
)

install(
    FILES
        "${STUB_OUTPUT_DIR}/_native.pyi"
        "${STUB_OUTPUT_DIR}/__init__.pyi"
    DESTINATION textmatch
)