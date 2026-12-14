#include <cstddef>
#include <meettext/algorithms/algorithm.hpp>
#include <meettext/engines/fuzzy_engine.hpp>
#include <memory>
#include <optional>
#include <stdexcept>
#include <string_view>
#include <utility>
#include <vector>

namespace engines = meettext::engines;
namespace algorithms = meettext::algorithms;

static size_t checkVectors(const std::vector<std::string_view>& input_list,
                           const std::vector<std::string_view>& target_list,
                           bool support_empty);
static size_t checkVectors(const std::vector<std::string_view>& input_list,
                           const std::vector<std::string_view>& target_list);
engines::FuzzyEngine::FuzzyEngine(std::shared_ptr<algorithms::Algorithm> algorithm) {
    if (algorithm == nullptr) {
        throw std::runtime_error("Algorithm cannot be null");
    }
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

std::optional<size_t>
engines::FuzzyEngine::findBestSentence(const std::vector<std::string_view>& input_list,
                                       const std::vector<std::string_view>& target_list) const {
    size_t vector_size = checkVectors(input_list, target_list, true);
    if (vector_size == 0) {
        return std::nullopt;
    }
    size_t max_index = 0;
    double max_pair_score = matchString(input_list[max_index], target_list[max_index]);

    for (size_t i = 0; i < vector_size; ++i) {
        std::string_view input_element = input_list[i];
        std::string_view target_element = target_list[i];
        double actual_pair_score = matchString(input_element, target_element);
        if (actual_pair_score > max_pair_score) {
            max_pair_score = actual_pair_score;
            max_index = i;
        };
    };
    // ALl values get crushed
    if (max_pair_score == 0) {
        return std::nullopt;
    }
    return max_index;
};

std::optional<size_t>
engines::FuzzyEngine::findBestSentence(const std::vector<std::string_view>& input_list,
                                       std::string_view target_match) const {
    size_t vector_size = input_list.size();
    if (vector_size == 0) {
        return std::nullopt;
    }
    size_t max_index = 0;
    double max_pair_score = matchString(input_list[max_index], target_match);

    for (size_t i = 0; i < vector_size; ++i) {
        std::string_view input_element = input_list[i];
        double actual_pair_score = matchString(input_element, target_match);
        if (actual_pair_score > max_pair_score) {
            max_pair_score = actual_pair_score;
            max_index = i;
        };
    };
    if (max_pair_score == 0) {
        return std::nullopt;
    }
    return max_index;
};

static size_t checkVectors(const std::vector<std::string_view>& input_list,
                           const std::vector<std::string_view>& target_list,
                           bool support_empty) {
    size_t length = input_list.size();
    if (length != target_list.size()) {
        throw std::length_error("Invalid list length (must be same)");
    }
    if (length == 0 && !support_empty) {
        throw std::runtime_error("List cannot be empty");
    }
    return length;
}
static size_t checkVectors(const std::vector<std::string_view>& input_list,
                           const std::vector<std::string_view>& target_list) {
    return checkVectors(input_list, target_list, false);
}