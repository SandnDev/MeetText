"""
Text matching library

"""

import os
import sys

if os.name == "nt" and os.path.isdir(sys.base_prefix):
    os.add_dll_directory(sys.base_prefix)

from ._native import Algorithm, FuzzyEngine, IndelAlgorithm

__all__ = ["Algorithm", "FuzzyEngine", "IndelAlgorithm"]
