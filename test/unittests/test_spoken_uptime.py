from types import SimpleNamespace

import pytest

import ovos_skill_diagnostics
from ovos_skill_diagnostics import SystemDiagnosticsSkill

# The units are those of CLDR (units/long/duration-*), except in kab and the Swedish "dag". The numbers are those of the
# CLDR RBNF cardinals, except in eu, gl, kab and oc, which have none.
DAY_TWO_HOURS_FIVE_MINUTES = {
    "ca-ES": "un dia dues hores cinc minuts",
    "da-DK": "en dag to timer fem minutter",
    "de-DE": "ein Tag zwei Stunden fünf Minuten",
    "en-US": "one day two hours five minutes",
    "es-CO": "un día dos horas cinco minutos",
    "es-ES": "un día dos horas cinco minutos",
    "eu-ES": "egun bat bi ordu bost minutu",
    "fa-IR": "یک روز و دو ساعت و پنج دقیقه",
    "fr-FR": "un jour deux heures cinq minutes",
    "gl-ES": "un día dúas horas cinco minutos",
    "it-IT": "un giorno due ore cinque minuti",
    "kab": "yiwen n wass snat n sswayeɛ xemsa n ddqayeq",
    "nl-NL": "één dag twee uur vijf minuten",
    "oc-FR": "un jorn doas oras cinc minutas",
    "pl-PL": "jeden dzień dwie godziny pięć minut",
    "pt-BR": "um dia duas horas cinco minutos",
    "pt-PT": "um dia duas horas cinco minutos",
    "ru-RU": "один день два часа пять минут",
    "sv-SE": "en dag två timmar fem minuter",
}


@pytest.mark.parametrize("lang, words", DAY_TWO_HOURS_FIVE_MINUTES.items())
def test_uptime_is_spoken_in_words(monkeypatch, lang, words):
    monkeypatch.setattr(ovos_skill_diagnostics.time, "time", lambda: 1_000_000.25)
    monkeypatch.setattr(ovos_skill_diagnostics.psutil, "boot_time", lambda: 1_000_000 - (86400 + 2 * 3600 + 5 * 60))
    spoken = []
    skill = SimpleNamespace(lang=lang, speak_dialog=lambda *args: spoken.append(args))
    SystemDiagnosticsSkill.handle_get_uptime(skill, None)
    assert spoken == [("uptime", {"uptime": words})]
