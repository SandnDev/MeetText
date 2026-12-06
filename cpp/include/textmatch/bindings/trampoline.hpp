#pragma once
#include <nanobind/stl/string_view.h>
#include <nanobind/trampoline.h>
#include <string_view>
#include <textmatch/algorithms/algorithm.hpp>

namespace meettext::bindings {

struct PyAlgorithm : public meettext::algorithms::Algorithm {
    NB_TRAMPOLINE(Algorithm);
    float match(std::string_view input, std::string_view target) const override {
        NB_OVERRIDE(match, input, target);
    }
};

} // namespace meettext::bindings
