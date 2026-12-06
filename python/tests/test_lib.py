import pytest

import meettext as tm


@pytest.fixture
def indel_algo() -> tm.IndelAlgorithm:
    return tm.IndelAlgorithm()


@pytest.fixture
def native_algo() -> tm.Algorithm:
    return tm.Algorithm()


@pytest.mark.parametrize(
    "input_text,target_text,expected",
    [
        ("Hi", "Hi", 100),
        ("Hello", "Hello", 100),
        ("", " ", 0),
        ("Hello!", "Bob", 0),
        (" ", " ", 100),
    ],
)
def test_native_match_algorithm(
    native_algo: tm.Algorithm, input_text: str, target_text: str, expected: int
) -> None:
    assert round(native_algo.match(input_text, target_text)) == expected


@pytest.mark.parametrize(
    "input_text,target_text,expected_percent",
    [
        ("Welcome", "Welcome", 100),
        ("", "", 100),
        ("Welcome", "Wilcome", 85),
        ("Hi", "Hey", 40),
        ("kitten", "sitting", 61),
        ("abc", "xyz", 0),
        ("Welcome", "", 0),
        ("", "Welcome", 0),
        ("welcome", "Welcome", 85),
        ("hello world", "world hello", 45),
    ],
)
def test_indel_algorithm(
    indel_algo: tm.IndelAlgorithm,
    input_text: str,
    target_text: str,
    expected_percent: int,
) -> None:
    m = round(indel_algo.match(input_text, target_text))  # prevent falsy errors
    assert m == expected_percent
