import pytest

import meettext as mt
import tests.dataset as dataset

ALL_STRING_CASES = [
    *dataset.COMMON_CASES,
    *dataset.UNICODE_CASES,
    *dataset.SPECIFIC_CASES,
]


@pytest.mark.parametrize(
    ("min_score", "input_text", "target_text", "expected"),
    ALL_STRING_CASES,
)
def test_match_algorithm_fuzzy_engine(
    min_score: int,
    input_text: str,
    target_text: str,
    expected: int,
):
    algorithm = mt.IndelAlgorithm(min_score)
    engine = mt.FuzzyEngine(algorithm=algorithm)
    assert engine.matchString(input_text, target_text) == algorithm.match(
        input_text, target_text
    )


@pytest.mark.parametrize(
    ("min_score", "input_text", "target_text", "expected"),
    ALL_STRING_CASES,
)
def test_match_expected_fuzzy_engine(
    min_score: int,
    input_text: str,
    target_text: str,
    expected: int,
):
    engine = mt.FuzzyEngine(mt.IndelAlgorithm(min_score))
    assert round(engine.matchString(input_text, target_text)) == expected


@pytest.mark.parametrize(
    ("min_score", "input_list", "target_list", "expected"),
    dataset.LIST_COMMON_CASE,
)
def test_match_list_expected_fuzzy_engine(
    min_score: int,
    input_list: list[str],
    target_list: list[str],
    expected: list[int],
):
    assert len(input_list) == len(target_list)
    engine = mt.FuzzyEngine(algorithm=mt.IndelAlgorithm(min_score))
    scores = [round(x) for x in engine.matchList(input_list, target_list)]
    assert scores == expected


@pytest.mark.parametrize(
    ("min_score", "input_list", "target_list", "expected"),
    dataset.LIST_COMMON_CASE,
)
def test_match_list_matches_algorithm_per_item(
    min_score: int,
    input_list: list[str],
    target_list: list[str],
    expected: list[int],
):
    algorithm = mt.IndelAlgorithm(min_score)
    engine = mt.FuzzyEngine(algorithm=algorithm)
    expected_scores = [
        algorithm.match(inp, tgt)
        for inp, tgt in zip(input_list, target_list, strict=True)
    ]
    assert engine.matchList(input_list, target_list) == expected_scores


@pytest.mark.parametrize(
    ("min_score", "input_text", "target_text", "expected"),
    ALL_STRING_CASES,
)
def test_match_list_single_item_fuzzy_engine(
    min_score: int,
    input_text: str,
    target_text: str,
    expected: int,
):
    engine = mt.FuzzyEngine(algorithm=mt.IndelAlgorithm(min_score))
    scores = [round(x) for x in engine.matchList([input_text], [target_text])]
    assert scores == [expected]


@pytest.mark.parametrize(
    ("input_list", "target_list"),
    [
        (["a"], ["a", "b"]),
        (["a", "b"], ["a"]),
        ([], ["a"]),
        (["a"], []),
    ],
)
def test_match_list_not_same_length_error(
    input_list: list[str],
    target_list: list[str],
):
    engine = mt.FuzzyEngine(algorithm=mt.IndelAlgorithm(0))
    with pytest.raises(ValueError):
        engine.matchList(input_list, target_list)


@pytest.mark.parametrize(
    ("min_score", "input_list", "target_list", "expected"),
    dataset.LIST_COMMON_CASE,
)
def test_match_list_native_algorithm(
    min_score: int,
    input_list: list[str],
    target_list: list[str],
    expected: list[int],
):
    algorithm = mt.Algorithm()
    engine = mt.FuzzyEngine(algorithm=algorithm)
    expected_scores = [
        algorithm.match(inp, tgt)
        for inp, tgt in zip(input_list, target_list, strict=True)
    ]
    assert engine.matchList(input_list, target_list) == expected_scores


ALGORITHMS = [
    pytest.param(
        lambda min_score: mt.IndelAlgorithm(min_score),
        id="indel",
    ),
    pytest.param(
        lambda min_score: mt.Algorithm(),
        id="native",
    ),
]


@pytest.mark.parametrize("algo_factory", ALGORITHMS)
@pytest.mark.parametrize(
    ("min_score", "input_list", "target_list", "expected_index"),
    dataset.FIND_BEST_MATCH_CASES,
)
def test_find_best_match_both_algorithms(
    algo_factory,
    min_score: int,
    input_list: list[str],
    target_list: list[str],
    expected_index: int,
):
    assert len(input_list) == len(target_list)
    engine = mt.FuzzyEngine(algorithm=algo_factory(min_score))
    assert engine.findBestMatch(input_list, target_list) == expected_index


@pytest.mark.parametrize("algo_factory", ALGORITHMS)
@pytest.mark.parametrize(
    ("min_score", "input_list", "target_list", "expected_index"),
    dataset.FIND_BEST_MATCH_CASES,
)
def test_find_best_match_matches_argmax_of_match_list(
    algo_factory,
    min_score: int,
    input_list: list[str],
    target_list: list[str],
    expected_index: int,
):
    engine = mt.FuzzyEngine(algorithm=algo_factory(min_score))
    scores = engine.matchList(input_list, target_list)
    best_score = max(scores)
    assert engine.findBestMatch(input_list, target_list) == scores.index(best_score)


@pytest.mark.parametrize("algo_factory", ALGORITHMS)
def test_find_best_match_empty_lists_error(algo_factory):
    engine = mt.FuzzyEngine(algorithm=algo_factory(0))
    with pytest.raises(RuntimeError, match="List cannot be empty"):
        engine.findBestMatch([], [])


@pytest.mark.parametrize("algo_factory", ALGORITHMS)
@pytest.mark.parametrize(
    ("input_list", "target_list"),
    [
        (["a"], ["a", "b"]),
        (["a", "b"], ["a"]),
        ([], ["a"]),
        (["a"], []),
    ],
)
def test_find_best_match_different_lengths_error(
    algo_factory,
    input_list: list[str],
    target_list: list[str],
):
    engine = mt.FuzzyEngine(algorithm=algo_factory(0))
    with pytest.raises(ValueError):
        engine.findBestMatch(input_list, target_list)
