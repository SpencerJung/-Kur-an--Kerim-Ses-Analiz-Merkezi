"""Focused tajweed detection tests for issue #1."""

import os
import sys


project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if project_root not in sys.path:
    sys.path.append(project_root)

from analysis.tajweed_detector import detect_all_tajweed
from analysis.text_parser import tokenize_arabic


def _rule_names(text: str) -> list[str]:
    return [rule.kural_adi for rule in detect_all_tajweed(tokenize_arabic(text))]


def test_detects_gunna_for_shadda_nun_and_mim():
    names = _rule_names("إِنَّ أَمَّا")
    assert names.count("gunna") >= 2


def test_detects_ihfa_for_nun_sukun_before_qaf():
    names = _rule_names("مِنْ قَبْلِ")
    assert "ihfa" in names


def test_detects_idgam_gunna_for_nun_sukun_before_waw():
    names = _rule_names("مِنْ وَالٍ")
    assert "idgam_gunna" in names


def test_detects_idgam_bilagunna_for_nun_sukun_before_ra():
    names = _rule_names("مِنْ رَبِّهِمْ")
    assert "idgam_bilagunna" in names


def test_detects_iklab_for_nun_sukun_before_ba():
    names = _rule_names("مِنْ بَعْدِ")
    assert "iklab" in names
    assert "ihfa" not in names


if __name__ == "__main__":
    test_detects_gunna_for_shadda_nun_and_mim()
    test_detects_ihfa_for_nun_sukun_before_qaf()
    test_detects_idgam_gunna_for_nun_sukun_before_waw()
    test_detects_idgam_bilagunna_for_nun_sukun_before_ra()
    test_detects_iklab_for_nun_sukun_before_ba()
    print("[OK] tajweed detector tests passed")
