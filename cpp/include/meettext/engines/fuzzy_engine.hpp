#include <meettext/algorithms/algorithm.hpp>
#include <memory>
#include <string_view>
#include <vector>

namespace meettext::engines {
class FuzzyEngine {
  public:
    std::shared_ptr<algorithms::Algorithm> algorithm;
    explicit FuzzyEngine(std::shared_ptr<algorithms::Algorithm> algorithm);

    /// @brief match the input with target with a basic verification
    /// @param input the text to match
    /// @param target the target to compare
    /// @return A similarity score between 0.0 and 100
    [[nodiscard]]
    double matchString(std::string_view input, std::string_view target) const;

    /// @brief match the input list with the correpsonding list
    /// @param input_list
    /// @param target_list
    /// @return list containing index corresponding output
    [[nodiscard]]
    std::vector<double> matchList(const std::vector<std::string_view>& input_list,
                                  const std::vector<std::string_view>& target_list) const;
};
} // namespace meettext::engines
