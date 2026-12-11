import pytest

import meettext as mt
import tests.dataset as dataset


@pytest.mark.parametrize(
    "min_score, input_text,target_text,expected",
    [*dataset.COMMON_CASES, *dataset.UNICODE_CASES, *dataset.SPECIFIC_CASES],
)
def test_native_match_algorithm(
    min_score: int,
    input_text: str,
    target_text: str,
    expected: int,
) -> None:
    algorithm = mt.Algorithm()
    match_rank = algorithm.match(input_text, target_text)
    if input_text == target_text:
        assert match_rank == 100
        return
    assert match_rank == 0
