"""Textmatch native backend"""

from collections.abc import Sequence

class Algorithm:
    def __init__(self) -> None: ...
    def match(self, input: str, target: str) -> float:
        """Compute a similarity score between 0.0 and 100.0 for two sentences."""

class IndelAlgorithm(Algorithm):
    def __init__(self, min_score: float = 0.0) -> None: ...

class FuzzyEngine:
    def __init__(self, algorithm: Algorithm) -> None: ...
    def matchString(self, input: str, target: str) -> float:
        """Match the string with an algorithm"""

    def findBestMatch(
        self, input_list: Sequence[str], target_list: Sequence[str]
    ) -> int:
        """Returns the strongest match in the input list and target list"""

    def matchList(
        self, input_list: Sequence[str], output_list: Sequence[str]
    ) -> list[float]:
        """
        Match a whole list (must be the same length) and returns a list (index of the input corresponding to the output)
        """
