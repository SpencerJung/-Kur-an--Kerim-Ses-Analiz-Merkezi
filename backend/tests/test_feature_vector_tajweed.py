"""Feature-vector application tests for tajweed rules."""

import os
import sys

import numpy as np


project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if project_root not in sys.path:
    sys.path.append(project_root)

from analysis.feature_vector import text_to_feature_vector


def test_iklab_increases_nasal_value_on_nun_position():
    fv = text_to_feature_vector("مِنْ بَعْدِ")
    assert np.max(fv.nazal_array) >= 0.8


def test_idgam_gunna_increases_nasal_value():
    fv = text_to_feature_vector("مِنْ وَالٍ")
    assert np.max(fv.nazal_array) >= 0.75


if __name__ == "__main__":
    test_iklab_increases_nasal_value_on_nun_position()
    test_idgam_gunna_increases_nasal_value()
    print("[OK] feature vector tajweed tests passed")
