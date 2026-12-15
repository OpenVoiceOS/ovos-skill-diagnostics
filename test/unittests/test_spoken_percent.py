"""spoken_percent writes psutil percents in words, fa and oc included.

Expected words come from ovos_number_parser.pronounce_number 24.7.0a1 on the same value.
"""
import importlib.util
from pathlib import Path

import pytest

_spec = importlib.util.spec_from_file_location(
    "diagnostics_skill", Path(__file__).resolve().parents[2] / "__init__.py")
skill = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(skill)


@pytest.mark.parametrize("percent,lang,expected", [
    (45.0, "fa-IR", "چهل و پنج"),
    (2.5, "fa-IR", "دو ممیز پنج"),
    (99.9, "fa", "نود و نه ممیز نه"),
    (45.0, "oc-FR", "quaranta cinc"),
    (2.5, "oc", "dos virgula cinc"),
])
def test_spoken_percent(percent, lang, expected):
    assert skill.spoken_percent(percent, lang) == expected
