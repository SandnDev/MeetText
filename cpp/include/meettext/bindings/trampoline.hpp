#pragma once
#include <meettext/algorithms/algorithm.hpp>
#include <nanobind/stl/string_view.h>
#include <nanobind/trampoline.h>
#include <string_view>

namespace meettext::bindings {

struct PyAlgorithm : public meettext::algorithms::Algorithm {
    NB_TRAMPOLINE(Algorithm);
    [[nodiscard]] double match(std::string_view input, std::string_view target) const override {
        NB_OVERRIDE(match, input, target); // NOLINT(readability-else-after-return,
                                           // readability-inconsistent-ifelse-braces)
    }
};

} // namespace meettext::bindings
