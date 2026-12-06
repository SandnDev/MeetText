"""MeetText native backend"""

class Algorithm:
    def __init__(self) -> None: ...
    def match(self, input: str, target: str) -> float:
        """Compute a similarity score between 0.0 and 100.0 for two sentences."""
        pass

class IndelAlgorithm(Algorithm):
    def __init__(self, min_score: float = 0.0) -> None: ...
