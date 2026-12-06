#include <nanobind/nanobind.h>
#include <nanobind/stl/string.h>
#include <nanobind/stl/string_view.h>
#include <textmatch/algorithms/algorithm.hpp>
#include <textmatch/algorithms/indel_algorithm.hpp>
#include <textmatch/bindings/trampoline.hpp>

namespace nb = nanobind;
namespace algorithm_tm = meettext::algorithms;
namespace bindings_tm = meettext::bindings;
NB_MODULE(_native, m) {
    m.doc() = "Textmatch native backend";
    nb::class_<algorithm_tm::Algorithm, bindings_tm::PyAlgorithm>(m, "Algorithm")
        .def(nb::init<>())
        .def("match",
             &algorithm_tm::Algorithm::match,
             nb::arg("input"),
             nb::arg("target"),
             "Compute a similarity score between 0.0 and 100.0 for two sentences.");

    nb::class_<meettext::algorithms::IndelAlgorithm, algorithm_tm::Algorithm>(m, "IndelAlgorithm")
        .def(nb::init<double>(), nb::arg("min_score") = 0.0);
}