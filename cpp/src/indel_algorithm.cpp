#include <rapidfuzz/fuzz.hpp>
#include <stdexcept>
#include <string_view>
#include <textmatch/algorithms/indel_algorithm.hpp>
using IndelAlgorithm = meettext::algorithms::IndelAlgorithm;
IndelAlgorithm::IndelAlgorithm(double min_score) {
    if (min_score > 100) {
        throw std::invalid_argument("'min_score' cannot be bigger than 100");
    }
    if (min_score < 0) {
        throw std::invalid_argument("'min_score' cannot be less than 0");
    }
    this->min_score = min_score;
}

float IndelAlgorithm::match(std::string_view input, std::string_view target) const {
    return rapidfuzz::fuzz::ratio(input, target, this->min_score);
}
