#include <meettext/algorithms/indel_algorithm.hpp>
#include <meettext/utf8_viewer.hpp>
#include <rapidfuzz/fuzz.hpp>
#include <stdexcept>
#include <string_view>

meettext::algorithms::IndelAlgorithm::IndelAlgorithm(double min_score) {
    if (!(min_score >= 0.0 && min_score <= 100.0)) {
        throw std::invalid_argument("'min_score' must be between 0 and 100");
    }
    this->min_score = min_score;
}

double
meettext::algorithms::IndelAlgorithm::match(std::string_view input,
                                            std::string_view target) const {

    return rapidfuzz::fuzz::ratio(utf8_viewer{input},
                                  utf8_viewer{target},
                                  this->min_score);
}
