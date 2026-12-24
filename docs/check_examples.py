#!/usr/bin/env python3
"""Compare the tables and examples of the pages with the source files.

Standard library only. The skill is read as text and as an AST, never imported.
"""
import ast
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCALE = ROOT / "locale"
LEADERS = ["pt-PT", "pt-BR", "es-CO", "fr-FR", "it-IT", "de-DE", "nl-NL",
           "da-DK", "kab", "hi-IN", "bn-IN", "mwr"]

errors = []
compared = {}


def check(group, ok, detail):
    compared[group] = compared.get(group, 0) + 1
    if not ok:
        errors.append(f"{group}: {detail}")


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def lines(path):
    return [line.strip() for line in read(path).splitlines() if line.strip()]


def table(page, header):
    """Data rows of the table whose header row starts with `header`."""
    rows, inside = [], False
    for line in read(page).splitlines():
        if line.startswith(header):
            inside = True
        elif inside and line.startswith("|"):
            if ":---" not in line:
                rows.append([cell.strip() for cell in line.strip("|").split(" | ")])
        elif inside:
            break
    check("tables", bool(rows), f"{page}: no table {header!r}")
    return rows


def expand(template):
    match = re.search(r"\[([^\[\]]*)\]", template)
    if match:
        options = ["", match.group(1)]
    else:
        match = re.search(r"\(([^()]*)\)", template)
        if not match:
            return {" ".join(template.split())}
        options = match.group(1).split("|")
    out = set()
    for option in options:
        out |= expand(template[:match.start()] + option + template[match.end():])
    return out


def sentences(locale, intent):
    path = LOCALE / locale / intent
    if not path.is_file():
        return set()
    return set().union(*(expand(line) for line in lines(path)))


INTENTS = sorted(p.name for p in (LOCALE / "en-US").glob("*.intent"))
LOCALES = sorted(p.name for p in LOCALE.iterdir() if any(p.glob("*.intent")))

# handlers: intent file -> dialogs, following the calls to other handlers
tree = ast.parse(read("__init__.py"))
skill = next(n for n in tree.body if isinstance(n, ast.ClassDef))
methods = {n.name: n for n in skill.body if isinstance(n, ast.FunctionDef)}


def dialogs(name, guards=()):
    found = []

    def walk(node, active):
        if isinstance(node, ast.If) and ast.dump(node.test) in active:
            for child in node.body:
                walk(child, active)
            return
        if isinstance(node, ast.If):
            for child in node.body:
                walk(child, active + (ast.dump(node.test),))
            for child in node.orelse:
                walk(child, active)
            return
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            if node.func.attr == "speak_dialog":
                found.append(node.args[0].value)
            elif node.func.attr in methods:
                found.extend(dialogs(node.func.attr, active))
        for child in ast.iter_child_nodes(node):
            walk(child, active)

    for statement in methods[name].body:
        walk(statement, guards)
    return list(dict.fromkeys(found))


handlers = {}
for name, node in methods.items():
    for decorator in node.decorator_list:
        if isinstance(decorator, ast.Call) and decorator.func.id == "intent_handler":
            handlers[decorator.args[0].value] = dialogs(name)

# intent table
rows = table("docs/voice-commands.md", "| Intent file |")
listed = [row[0].strip("`") for row in rows]
check("intents", sorted(listed) == INTENTS == sorted(handlers),
      f"table {sorted(listed)} != locale {INTENTS} != handlers {sorted(handlers)}")
for intent, say, spoken in rows:
    intent = intent.strip("`")
    check("intent sentences", say.strip('"') in sentences("en-US", intent),
          f"{say} is not a sentence of {intent}")
    check("intent dialogs", re.findall(r"`([^`]+)`", spoken) == handlers.get(intent),
          f"{intent}: table {spoken} != code {handlers.get(intent)}")

# README sentences and answers
for say, _, answers in table("README.md", "| You say |"):
    say = say.strip('"')
    hits = [i for i in INTENTS if say in sentences("en-US", i)]
    check("README sentences", len(hits) == 1, f"{say!r} is in {hits}")
    if len(hits) != 1:
        continue
    spoken = {line for d in handlers[hits[0]]
              for line in lines(f"locale/en-US/{d}.dialog")}
    for answer in re.findall(r'"([^"]+)"', answers):
        check("README answers", answer in spoken,
              f"{answer!r} is not a dialog line of {hits[0]}")

other = re.findall(r'"([^"]+)" \(([a-z]{2}-[A-Z]{2})\)', read("README.md"))
check("other languages", len(other) >= 2, "README has no sentence in other languages")
for say, locale in other:
    check("other languages", any(say in sentences(locale, i) for i in INTENTS),
          f"{say!r} is in no intent of {locale}")

# language table
rows = table("docs/voice-commands.md", "| Locale | Say |")
listed = [row[0] for row in rows]
expected = LEADERS + sorted(set(LOCALES) - set(LEADERS))
check("locale order", listed == expected, f"table {listed} != {expected}")
for locale, say in rows:
    if say == "not supported":
        check("locale sentences", locale not in LOCALES, f"{locale} has intent files")
    else:
        check("locale sentences",
              say.strip('"') in sentences(locale, "query_kernel_version.intent"),
              f"{say} is not a kernel sentence of {locale}")

blacklist = lines("locale/sv-SE/query_user_lang.blacklist")
for word in re.findall(r'for example "([^"]+)"', read("docs/voice-commands.md")):
    check("blacklist", word in blacklist, f"{word!r} is not in the sv-SE blacklist")

counts = re.search(r"(\d+) intents in (\d+) locales", read("docs/index.md"))
check("counts", counts and counts.groups() == (str(len(INTENTS)), str(len(LOCALES))),
      f"index.md counts != {len(INTENTS)} intents, {len(LOCALES)} locales")

# install line and skill id
project = tomllib.loads(read("pyproject.toml"))["project"]
skill_id = next(iter(project["entry-points"]["opm.skill"]))
installed = re.search(r"uv pip install --prerelease=allow (\S+)", read("README.md"))
check("package", installed and installed.group(1) == project["name"],
      f"install line != {project['name']}")
check("skill id", f"skill ID is `{skill_id}`" in read("README.md"),
      f"README does not give {skill_id}")

# source calls named in the answers table
source = read("__init__.py").replace('"', "'")

# settings keys of the README against the names that the skill reads
reads = {"lang": "self.core_lang", "secondary_langs": "self.secondary_langs",
         "location.city.name": ".get('location', {}).get('city', {}).get('name')"}
keys = [row[0].strip("`") for row in table("README.md", "| Key |")]
check("settings keys", keys == list(reads), f"table {keys} != {list(reads)}")
for key, code in reads.items():
    check("settings keys", code in source, f"{key}: {code} is not in __init__.py")

for value, origin in table("docs/answers.md", "| Value | Source |"):
    for name in re.findall(r"`([^`]+)`", origin):
        code = (".get('location', {}).get('city', {}).get('name')"
                if name == "location.city.name" else name.removesuffix("()"))
        check("sources", code in source, f"{value}: {name} is not in __init__.py")


# spoken percent rows against the test tables
def assigned_rows(path, name):
    for node in ast.walk(ast.parse(read(path))):
        if isinstance(node, ast.Assign) and ast.unparse(node.targets[0]) == name:
            return ast.literal_eval(node.value)
        if isinstance(node, ast.Call) and getattr(node.func, "attr", "") == name:
            return ast.literal_eval(node.args[1])
    return []


unit = assigned_rows("test/unittests/test_spoken_percent.py", "parametrize")
e2e = assigned_rows("test/end2end/test_effect_spoken_percent.py", "ROWS")
for locale, value, words in table("docs/answers.md", "| Locale | Value |"):
    ok = (locale, float(value), words) in unit or any(
        row[0] == locale and value == "99.9" and row[2].startswith(words + " ")
        for row in e2e)
    check("percent words", ok, f"{locale} {value} {words!r} is in no test")

# unit names and the size example
function = next(n for n in tree.body
                if isinstance(n, ast.FunctionDef) and n.name == "nice_bytes")
unit_lists = [ast.literal_eval(n.value) for n in ast.walk(function)
              if isinstance(n, ast.Assign) and isinstance(n.value, ast.List)]
binary = next(u for u in unit_lists if "Kibibytes" in u)
named = re.search(r"a binary unit: (.+?)\. The unit names", read("docs/answers.md"))
check("units", named and re.split(r", | or ", named.group(1)) == binary,
      f"unit list != {binary}")

test = ast.parse(read("test/unittests/test_new_handlers.py"))
sizes = next(ast.literal_eval(n.args[1]) for n in ast.walk(test)
             if isinstance(n, ast.Call)
             and getattr(n.func, "attr", "") == "assert_called_once_with"
             and n.args and getattr(n.args[0], "value", "") == "disk_space")
example = re.search(r"```text\n(.+)\n```", read("docs/answers.md")).group(1)
check("size example",
      example in [line.format(**sizes) for line in lines("locale/en-US/disk_space.dialog")],
      f"{example!r} is no rendering of disk_space.dialog with {sizes}")

for group, number in compared.items():
    print(f"{group}: {number} compared")
print("NOT CHECKED (not in this repository): mycroft.conf defaults (ovos-config), "
      "language word lists (ovos-lang-parser), the PyPI releases")
for error in errors:
    print("FAIL", error)
print(f"{sum(compared.values())} comparisons, {len(errors)} differences")
sys.exit(1 if errors else 0)
