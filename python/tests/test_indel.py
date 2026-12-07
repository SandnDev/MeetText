import pytest

import meettext as mt
import tests.dataset as dataset
from meettext import IndelAlgorithm


@pytest.mark.parametrize(
    argnames=["min_score", "input_text", "target_text", "expected"],
    argvalues=[*dataset.COMMON_CASES, *dataset.UNICODE_CASES, *dataset.SPECIFIC_CASES],
)
def test_indel_min_score_cutoff(
    min_score: float, input_text: str, target_text: str, expected: int
) -> None:
    algo = mt.IndelAlgorithm(min_score=min_score)
    assert round(algo.match(input_text, target_text)) == expected


@pytest.mark.parametrize(
    "min_score, input_text,target_text,expected_percent",
    [*dataset.COMMON_CASES, *dataset.UNICODE_CASES, *dataset.SPECIFIC_CASES],
)
def test_indel_algorithm(
    min_score: int,
    input_text: str,
    target_text: str,
    expected_percent: int,
) -> None:
    indel_algo = IndelAlgorithm(min_score)
    m = round(indel_algo.match(input_text, target_text))
    assert m == expected_percent


@pytest.mark.parametrize("invalid_score", [-0.1, -50.0, 100.1, 150.0, float("nan")])
def test_indel_invalid_min_score(invalid_score: float) -> None:
    with pytest.raises(ValueError):
        mt.IndelAlgorithm(min_score=invalid_score)
