#include <algorithm>
#include <cstddef>
#include <meettext/algorithms/algorithm.hpp>
#include <meettext/engines/fuzzy_engine.hpp>
#include <memory>
#include <stdexcept>
#include <string_view>
#include <utility>
#include <vector>

namespace engines = meettext::engines;
namespace algorithms = meettext::algorithms;

inline size_t checkVectors(const std::vector<std::string_view>& input_list,
                           const std::vector<std::string_view>& target_list);
engines::FuzzyEngine::FuzzyEngine(std::shared_ptr<algorithms::Algorithm> algorithm) {
    this->algorithm = std::move(algorithm);
}
double engines::FuzzyEngine::matchString(std::string_view input, std::string_view target) const {
    return algorithm->match(input, target);
};

std::vector<double>
engines::FuzzyEngine::matchList(const std::vector<std::string_view>& input_list,
                                const std::vector<std::string_view>& target_list) const {
    size_t output_length = checkVectors(input_list, target_list);
    std::vector<double> output_list;
    output_list.reserve(output_length);
    for (size_t i = 0; i < input_list.size(); ++i) {
        output_list.push_back(algorithm->match(input_list[i], target_list[i]));
    }
    return output_list;
};

size_t engines::FuzzyEngine::findBestMatch(const std::vector<std::string_view>& input_list,
                                           const std::vector<std::string_view>& target_list) const {
    std::vector<double> full_list = this->matchList(input_list, target_list);
    auto it = std::ranges::max_element(full_list);
    return static_cast<size_t>(std::ranges::distance(full_list.begin(), it));
};

inline size_t checkVectors(const std::vector<std::string_view>& input_list,
                           const std::vector<std::string_view>& target_list) {
    size_t length = input_list.size();
    if (length != target_list.size()) {
        throw std::length_error("Invalid list length (must be same)");
    }
    if (length == 0) {
        throw std::runtime_error("List cannot be empty");
    }
    return length;
}