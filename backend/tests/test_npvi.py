"""nPVI formula tests."""

import os
import sys

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if project_root not in sys.path:
    sys.path.append(project_root)

from analysis.feature_vector import npvi


def test_npvi_matches_pairwise_normalized_formula():
    values = [1.0, 3.0, 4.0]
    expected = (100.0 / 2.0) * ((2.0 / 2.0) + (1.0 / 3.5))
    assert abs(npvi(values) - expected) < 1e-9


def test_npvi_returns_zero_for_short_input():
    assert npvi([]) == 0.0
    assert npvi([120.0]) == 0.0
if __name__ == "__main__":
    test_npvi_matches_pairwise_normalized_formula()
    test_npvi_returns_zero_for_short_input()
    print("[OK] nPVI tests passed")
