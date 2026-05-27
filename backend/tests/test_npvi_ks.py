"""KS integration tests for rhythmic nPVI comparisons."""

import os
import sys

import pandas as pd


project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if project_root not in sys.path:
    sys.path.append(project_root)

from analysis.statistical_engine import compare_groups


def test_compare_groups_adds_ks_for_npvi_metric():
    quran_df = pd.DataFrame({"ritmik_duzgunluk_npvi": [10.0, 11.0, 12.0, 13.0]})
    control_df = pd.DataFrame({"ritmik_duzgunluk_npvi": [20.0, 21.0, 22.0, 23.0]})

    result = compare_groups(quran_df, control_df, "ritmik_duzgunluk_npvi")

    assert result["metric"] == "ritmik_duzgunluk_npvi"
    assert result["ks_statistic"] >= 0.0
    assert result["ks_p_value"] >= 0.0


def test_compare_groups_leaves_non_npvi_ks_fields_nan():
    quran_df = pd.DataFrame({"f1_ortalama": [1.0, 2.0, 3.0, 4.0]})
    control_df = pd.DataFrame({"f1_ortalama": [2.0, 3.0, 4.0, 5.0]})

    result = compare_groups(quran_df, control_df, "f1_ortalama")

    assert result["metric"] == "f1_ortalama"
    assert pd.isna(result["ks_statistic"])
    assert pd.isna(result["ks_p_value"])


if __name__ == "__main__":
    test_compare_groups_adds_ks_for_npvi_metric()
    test_compare_groups_leaves_non_npvi_ks_fields_nan()
    print("[OK] nPVI KS tests passed")
