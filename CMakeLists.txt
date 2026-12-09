cmake_minimum_required(VERSION 3.24)

project(
meettext 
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
# ask python for da nanobind 
execute_process(
    COMMAND "${Python_EXECUTABLE}" -m nanobind --cmake_dir
    OUTPUT_STRIP_TRAILING_WHITESPACE
    OUTPUT_VARIABLE nanobind_ROOT
)
find_package(nanobind CONFIG REQUIRED)

FetchContent_Declare(rapidfuzz
  GIT_REPOSITORY https://github.com/rapidfuzz/rapidfuzz-cpp.git
  GIT_TAG "v3.3.5" # lastest release
  GIT_SHALLOW TRUE 
  )
FetchContent_MakeAvailable(rapidfuzz)
# C++ library core
add_library(meettext_core STATIC
    cpp/src/indel_algorithm.cpp
    cpp/src/fuzzy_engine.cpp
)
target_include_directories(meettext_core PUBLIC
    ${CMAKE_CURRENT_SOURCE_DIR}/cpp/include
)
set_target_properties(meettext_core PROPERTIES
    POSITION_INDEPENDENT_CODE ON
)

# Python module
nanobind_add_module(_native
    cpp/src/bindings.cpp
)
target_link_libraries(meettext_core PRIVATE rapidfuzz::rapidfuzz)
if(MINGW)
    target_link_options(_native PRIVATE -static-libgcc -static-libstdc++ -static)
endif()
target_link_libraries(_native PRIVATE meettext_core)

# Make the python/meettext dir
set(PYTHON_PKG_DIR "${CMAKE_CURRENT_SOURCE_DIR}/python/meettext")
file(MAKE_DIRECTORY "${PYTHON_PKG_DIR}")
 
set(STUB_OUTPUT_DIR "${CMAKE_CURRENT_BINARY_DIR}/stubs")
file(MAKE_DIRECTORY "${STUB_OUTPUT_DIR}")

# SKDB_BUILD for uv/pip
if(NOT SKBUILD)
    file(MAKE_DIRECTORY "${PYTHON_PKG_DIR}")
    set(STUB_OUTPUT_FILE "${PYTHON_PKG_DIR}/_native.pyi")

    set_target_properties(_native PROPERTIES
        LIBRARY_OUTPUT_DIRECTORY "${PYTHON_PKG_DIR}"
        RUNTIME_OUTPUT_DIRECTORY "${PYTHON_PKG_DIR}"
        LIBRARY_OUTPUT_DIRECTORY_DEBUG "${PYTHON_PKG_DIR}"
        LIBRARY_OUTPUT_DIRECTORY_RELEASE "${PYTHON_PKG_DIR}"
        RUNTIME_OUTPUT_DIRECTORY_DEBUG "${PYTHON_PKG_DIR}"
        RUNTIME_OUTPUT_DIRECTORY_RELEASE "${PYTHON_PKG_DIR}"
    )
else()
    set(STUB_OUTPUT_FILE "${CMAKE_CURRENT_BINARY_DIR}/_native.pyi")
endif()


nanobind_add_stub(
    _native_stub
    MODULE _native
    OUTPUT "${STUB_OUTPUT_FILE}"
    PYTHON_PATH "$<TARGET_FILE_DIR:_native>"
    DEPENDS _native
)

# Install targets and stubs
install(
    TARGETS _native
    LIBRARY DESTINATION meettext
    RUNTIME DESTINATION meettext
)

install(
    FILES "${STUB_OUTPUT_FILE}"
    DESTINATION meettext
)