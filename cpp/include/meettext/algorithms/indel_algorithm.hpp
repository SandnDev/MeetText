#pragma once
#include <meettext/algorithms/algorithm.hpp>
#include <string_view>
namespace meettext::algorithms {

class IndelAlgorithm : public meettext::algorithms::Algorithm {
  public:
    /// @brief between 0-100
    double min_score = 0;

    IndelAlgorithm(double min_score);
    /// @brief indel match
    /// @param input first sentence to match
    /// @param target second sentence to match
    /// @return score between 0-100
    [[nodiscard]] double match(std::string_view input,
                               std::string_view target) const override;
};
} // namespace meettext::algorithms