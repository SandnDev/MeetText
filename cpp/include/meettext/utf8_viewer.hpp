#include <string_view>
#include <utf8.h>

struct utf8_viewer {
    std::string_view sv;
    [[nodiscard]]
    auto begin() const {
        return utf8::iterator<std::string_view::const_iterator>(sv.begin(),
                                                                sv.begin(),
                                                                sv.end());
    }

    [[nodiscard]]
    auto end() const {
        return utf8::iterator<std::string_view::const_iterator>(sv.end(),
                                                                sv.begin(),
                                                                sv.end());
    }
};