import pytest

import meettext as mt


@pytest.fixture
def fuzzy_engine_basic_algorithm() -> mt.FuzzyEngine:
    return mt.FuzzyEngine(mt.Algorithm())


@pytest.fixture
def indel_algo() -> mt.IndelAlgorithm:
    return mt.IndelAlgorithm()


@pytest.fixture
def native_algo() -> mt.Algorithm:
    return mt.Algorithm()
