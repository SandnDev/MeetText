import pytest

import meettext as mt


@pytest.fixture
def indel_algo() -> mt.IndelAlgorithm:
    return mt.IndelAlgorithm()


@pytest.fixture
def native_algo() -> mt.Algorithm:
    return mt.Algorithm()
