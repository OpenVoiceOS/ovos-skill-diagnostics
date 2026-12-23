import pytest

from ovos_skill_diagnostics import spoken_percent


@pytest.mark.parametrize("lang,percent,words", [
    # Unicode CLDR RBNF fa: "3: سه;", "50: پنجاه"
    ("fa-IR", 3.0, "سه"),
    ("fa-IR", 50.0, "پنجاه"),
    # languagesandnumbers.com, "Counting in Kabyle": "tlata" is 3
    ("kab", 3.0, "tlata"),
    # numtag has no source for Kabyle decimals
    ("kab", 99.9, "99.9"),
])
def test_percent_is_spoken_in_words(lang, percent, words):
    assert spoken_percent(percent, lang) == words
