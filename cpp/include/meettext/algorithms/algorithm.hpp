#pragma once
#include <string_view>

/// @brief base class for all algorithms
namespace meettext::algorithms {

class Algorithm {
  public:
    virtual ~Algorithm() = default;
    explicit Algorithm() = default;
    /// @brief match the input with target with a basic verification
    /// @param input the text to match
    /// @param target the target to compare
    /// @return A similarity score between 0.0 and 100
    [[nodiscard]]
    virtual double match(std::string_view input,
                         std::string_view target) const {
        return (input == target) ? 100.0 : 0.0;
    }
};
}; // namespace meettext::algorithms