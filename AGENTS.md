# ovos-skill-diagnostics

An OpenVoiceOS skill that answers spoken questions about the machine that runs it. The whole skill is `SystemDiagnosticsSkill` in `__init__.py`.

## Map

| Path | Holds |
| :--- | :--- |
| `__init__.py` | The intent handlers and the helpers `spoken_percent`, `has_nvidia_gpu` and `nice_bytes`. |
| `locale/<locale>/` | `.intent`, `.dialog` and `skill.json` files. `sv-SE` also has one `.blacklist` file. |
| `pyproject.toml` | Dependencies, the `test` extra and the `opm.skill` entry point. The package directory is the repository root. |
| `version.py` | The version. `release_workflow.yml` and `publish_stable.yml` write it. |
| `test/unittests/` | Handler, helper and locale file tests. |
| `test/end2end/` | ovoscope routing and speech tests, with golden and negative utterances. |
| `docs/` | The documentation pages and `check_examples.py`. |

## Setup and tests

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e '.[test]'
.venv/bin/pytest test/unittests     # build-tests.yml
.venv/bin/pytest test/end2end/      # ovoscope.yml, gets the intent models from the network
ruff check                          # lint.yml
python3 docs/check_examples.py      # the tables in README.md and docs/
```

`coverage.yml` runs `test/`. All workflow files are in `.github/workflows/`.

## Rules that the tests and workflows enforce

- `en-US` has 13 intent files, and every locale has a file with each of those names (`test_locale_intent_parity.py`).
- In one locale, `query_langs.intent` and `query_extra_langs.intent` share no sentence (`test_no_intent_overlap.py`).
- Each locale with intent files has a `golden_utterances_<locale>.jsonl` file (`test_golden_utterances.py`).
- A golden utterance that misses its intent, or a negative utterance that reaches an intent of this skill, skips its test and counts as a misroute (`test_golden_utterances.py`).
- The end2end run fails when the share of correct routing checks is below `ovoscope_min_routing_rate` in `pyproject.toml`, which is 0.85. A negative utterance that reaches no intent of this skill is not in that share.
- Each registered intent is a class of the m2v classifier model (`test_m2v_gate.py`). An added intent needs a model that knows its label.
- `locale/en-US` must exist (`skill-check.yml`).

## Docs

`docs/check_examples.py` reads the source files and test files and compares them with the tables. Change the page in the same commit as the code. The script needs no installed package.
