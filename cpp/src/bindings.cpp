#include "nanobind/nb_defs.h"

#include <meettext/algorithms/algorithm.hpp>
#include <meettext/algorithms/indel_algorithm.hpp>
#include <meettext/bindings/algorithm_trampoline.hpp>
#include <meettext/engines/fuzzy_engine.hpp>
#include <memory>
#include <nanobind/nanobind.h>
#include <nanobind/stl/optional.h>
#include <nanobind/stl/shared_ptr.h>
#include <nanobind/stl/string.h>
#include <nanobind/stl/string_view.h>
#include <nanobind/stl/vector.h>
#include <string_view>
#include <vector>

namespace nb = nanobind;
namespace algorithm = meettext::algorithms;
namespace bindings = meettext::bindings;
namespace engines = meettext::engines;
NB_MODULE(_native, m) {

    m.doc() = "Textmatch native backend";
    nb::class_<algorithm::Algorithm, bindings::PyAlgorithm>(m, "Algorithm")
        .def(nb::init<>())
        .def("match",
             &algorithm::Algorithm::match,
             nb::arg("input"),
             nb::arg("target"),
             "Compute a similarity score between 0.0 and 100.0 for two "
             "sentences.");

    nb::class_<meettext::algorithms::IndelAlgorithm, algorithm::Algorithm>(m, "IndelAlgorithm")
        .def(nb::init<double>(), nb::arg("min_score") = 0.0);
    nb::class_<engines::FuzzyEngine>(m, "FuzzyEngine")
        .def(nb::init<std::shared_ptr<algorithm::Algorithm>>(), nb::arg("algorithm"))
        .def("matchString",
             &engines::FuzzyEngine::matchString,
             "Match the string with an algorithm",
             nb::arg("input"),
             nb::arg("target"))
        .def("findBestMatch",
             nb::overload_cast<const std::vector<std::string_view>&,
                               const std::vector<std::string_view>&>(
                 &engines::FuzzyEngine::findBestSentence,
                 nb::const_),
             "Returns the strongest match in the input list and target list. Returns -1 "
             "if nothing is"
             "found (all values to 0)",
             nb::arg("input_list"),
             nb::arg("target_match"))
        .def("findBestMatch",
             nb::overload_cast<const std::vector<std::string_view>&, std::string_view>(
                 &engines::FuzzyEngine::findBestSentence,
                 nb::const_),
             "Returns the strongest match in all the list and the target. Returns -1 if nothing is "
             "found (all values to 0)",
             nb::arg("input_list"),
             nb::arg("target_match"))
        .def("matchList",
             &engines::FuzzyEngine::matchList,
             "Match a whole list (must be the same length) and returns a list (index of the input "
             "corresponding to the output)",
             nb::arg("input_list"),
             nb::arg("output_list"));
}