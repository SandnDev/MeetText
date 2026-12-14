#include <cstddef>
#include <meettext/algorithms/algorithm.hpp>
#include <memory>
#include <optional>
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

    /// @brief find the candidat in the entiere list with the best score (target_list[i] match
    /// input_list[i] only)
    /// @param input_list The list containing input
    /// @param target_list The list containing targets
    /// @return index input with the best score
    [[nodiscard]]
    std::optional<size_t> findBestSentence(const std::vector<std::string_view>& input_list,
                                           const std::vector<std::string_view>& target_list) const;

    /// @brief find the candidat in the entiere list with the best score
    /// @param input_list The list containing input
    /// @param target_list The target sentence
    /// @return index input with the best score
    [[nodiscard]]
    std::optional<size_t> findBestSentence(const std::vector<std::string_view>& input_list,
                                           std::string_view target_match) const;

    /// @brief match the input list with the correpsonding list
    /// @param input_list The list containing input
    /// @param target_list The list containing targets
    /// @return list containing index corresponding output
    [[nodiscard]]
    std::vector<double> matchList(const std::vector<std::string_view>& input_list,
                                  const std::vector<std::string_view>& target_list) const;
};
} // namespace meettext::engines
