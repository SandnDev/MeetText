import pytest

UNICODE_CASES = [
    pytest.param(0, "Café", "Cafe", 75, id="cafe-accent"),
    pytest.param(0, "We can use é!", "We cannot use é...", 77, id="french-sentence"),
    pytest.param(0, "naïve", "naive", 80, id="diaeresis"),
    pytest.param(0, "résumé", "resume", 67, id="double-accent"),
    pytest.param(0, "日本語", "日本", 80, id="kanji"),
    pytest.param(0, "🚀🔥", "🚀💧", 50, id="emoji-pair"),
    pytest.param(0, "👨‍👩‍👧‍👦", "👨‍👩‍👧‍👦", 100, id="zwj-family-emoji"),
    pytest.param(0, "📄✅", "📄✅", 100, id="emoji-exact"),
    pytest.param(0, "Crème brûlée", "Creme brulee", 75, id="crème-brûlée"),
    pytest.param(0, "straße", "strasse", 77, id="german-eszett"),
    pytest.param(0, "Привет мир", "Привет", 75, id="cyrillic"),
    pytest.param(50, "Café", "Cafe", 75, id="cafe-cutoff-50-pass"),
    pytest.param(75, "Café", "Cafe", 75, id="cafe-cutoff-75-exact-pass"),
    pytest.param(76, "Café", "Cafe", 0, id="cafe-cutoff-76-fail"),
    pytest.param(50, "🚀🔥", "🚀💧", 50, id="emoji-cutoff-50-pass"),
    pytest.param(51, "🚀🔥", "🚀💧", 0, id="emoji-cutoff-51-fail"),
    pytest.param(100, "📄✅", "📄✅", 100, id="emoji-cutoff-100-pass"),
    pytest.param(100, "📄✅", "📄❌", 0, id="emoji-cutoff-100-fail"),
]

SPECIFIC_CASES = [
    pytest.param(0, "Hi!", "Hi", 80, id="punctuation-end"),
    pytest.param(0, "Hello", "Hello", 100, id="exact-hello"),
    pytest.param(0, "", " ", 0, id="empty-vs-space"),
    pytest.param(0, "Hello!", "B0b", 0, id="completely-different"),
    pytest.param(0, " ", " ", 100, id="single-space-exact"),
    pytest.param(0, "   ", " ", 50, id="multiple-spaces"),
    pytest.param(0, "test\nline", "test line", 89, id="newline-vs-space"),
    pytest.param(0, "12345", "12354", 80, id="digits-transposition"),
    pytest.param(80, "Hi!", "Hi", 80, id="hi-cutoff-80-pass"),
    pytest.param(81, "Hi!", "Hi", 0, id="hi-cutoff-81-fail"),
    pytest.param(95, "Hello", "Hello", 100, id="hello-cutoff-95-pass"),
    pytest.param(10, "", " ", 0, id="empty-space-cutoff-10"),
]

COMMON_CASES = [
    pytest.param(0, "Welcome", "Welcome", 100, id="welcome-exact"),
    pytest.param(0, "", "", 100, id="both-empty"),
    pytest.param(0, "abc", "xyz", 0, id="no-common-chars"),
    pytest.param(0, "Welcome", "", 0, id="target-empty"),
    pytest.param(0, "", "Welcome", 0, id="input-empty"),
    pytest.param(0, "Welcome", "Wilcome", 86, id="single-typo"),
    pytest.param(0, "welcome", "Welcome", 86, id="case-difference"),
    pytest.param(0, "Hi", "Hey", 40, id="short-words"),
    pytest.param(0, "kitten", "sitting", 62, id="classic-kitten-sitting"),
    pytest.param(0, "hello world", "world hello", 45, id="swapped-words"),
    pytest.param(0, "Saturday", "Sunday", 71, id="saturday-sunday"),
    pytest.param(0, "algorithm", "altruistic", 53, id="algorithm-altruistic"),
    pytest.param(0, "meettext", "meet_text", 94, id="underscore-insertion"),
    pytest.param(85, "Welcome", "Wilcome", 86, id="typo-cutoff-85-pass"),
    pytest.param(86, "Welcome", "Wilcome", 0, id="typo-cutoff-86-fail"),
    pytest.param(60, "kitten", "sitting", 62, id="kitten-cutoff-60-pass"),
    pytest.param(65, "kitten", "sitting", 0, id="kitten-cutoff-65-fail"),
    pytest.param(50, "hello world", "world hello", 0, id="swapped-cutoff-50-fail"),
    pytest.param(100, "", "", 100, id="both-empty-cutoff-100"),
]

LIST_COMMON_CASE = [
    pytest.param(
        0, ["Welcome", "user"], ["Welcome", "user"], [100, 100], id="exact-list"
    ),
    pytest.param(
        0, ["hello", "world"], ["world", "hello"], [20, 20], id="swapped-items"
    ),
    pytest.param(0, ["Café", "naïve"], ["Cafe", "naive"], [75, 80], id="unicode-items"),
    pytest.param(0, ["🚀🔥", "📄✅"], ["🚀💧", "📄✅"], [50, 100], id="emoji-items"),
    pytest.param(0, ["dup", "dup"], ["dup", "other"], [100, 0], id="duplicates"),
    pytest.param(0, ["abc", "def"], ["xyz", "uvw"], [0, 0], id="no-match"),
    pytest.param(
        0,
        ["test\nline", "12345"],
        ["test line", "12354"],
        [89, 80],
        id="whitespace-and-digits",
    ),
    pytest.param(
        80, ["Welcome", "user"], ["Welcome", "user"], [100, 100], id="cutoff-pass"
    ),
    pytest.param(
        90, ["Welcome", "user"], ["Welcome", "UsER"], [100, 0], id="cutoff-fail"
    ),
]

FIND_BEST_MATCH_CASES = [
    pytest.param(
        0, ["abc", "hello", "xyz"], ["def", "hello", "uvw"], 1, id="best-in-middle"
    ),
    pytest.param(
        0,
        ["first", "second", "third"],
        ["first", "second", "third"],
        0,
        id="tie-keeps-first-index",
    ),
    pytest.param(0, ["a", "b", "last"], ["x", "y", "last"], 2, id="best-at-end"),
    pytest.param(
        0, ["abc", "def", "ghi"], ["xyz", "uvw", "rst"], 0, id="all-zero-keeps-first"
    ),
    pytest.param(0, ["🚀🔥", "📄✅", "💧"], ["🚀💧", "📄✅", "🔥"], 1, id="emoji-best"),
    pytest.param(
        0, ["日本語", "Привет"], ["日本", "Привет мир"], 0, id="kanji-vs-cyrillic"
    ),
    pytest.param(
        0,
        ["Welcome", "Wilcome", "Welcme"],
        ["Welcome", "Welcome", "Welcome"],
        0,
        id="gradual-typos",
    ),
    pytest.param(
        0,
        ["test\nline", "12345", "nope"],
        ["test line", "12354", "yep"],
        0,
        id="newline-vs-transposition",
    ),
    pytest.param(0, ["   ", " ", "abc"], [" ", " ", "xyz"], 1, id="spaces-exact-match"),
    pytest.param(
        0,
        ["dup", "dup", "exact"],
        ["dup", "other", "exact"],
        0,
        id="duplicate-tie-first",
    ),
    pytest.param(
        80, ["abc", "hello", "xyz"], ["def", "hello", "uvw"], 1, id="with-min-score-80"
    ),
]
