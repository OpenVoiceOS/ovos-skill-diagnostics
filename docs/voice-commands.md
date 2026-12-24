# Voice commands
<!-- agent-hint
covers: the intents of the skill, the dialog files that each one speaks and the locales.
source: __init__.py, locale/
generated: no
verify: python3 docs/check_examples.py
see: answers.md
-->

This page lists each intent of the skill with one sentence that starts it. It also lists the languages.

## Intents

| Intent file | Say (en-US) | Dialog files it speaks |
| :--- | :--- | :--- |
| `query_kernel_version.intent` | "what is your kernel version" | `kernel_version` |
| `query_gpu.intent` | "do you have a gpu" | `has_gpu`, `no_gpu` |
| `query_cpu_usage.intent` | "what is your cpu usage" | `cpu_percent` |
| `query_memory_usage.intent` | "how much memory are you using" | `current_memory`, `available_memory` |
| `query_disk_space.intent` | "how much disk space is left" | `disk_space` |
| `query_uptime.intent` | "tell me your uptime" | `uptime` |
| `query_core_version.intent` | "what version of ovos is installed" | `core_version` |
| `query_user_location.intent` | "where am i" | `user_location` |
| `query_ovos_location.intent` | "where are you" | `system_location` |
| `query_user_lang.intent` | "what language am i speaking" | `current_lang` |
| `query_primary_lang.intent` | "what is your primary language" | `primary_lang` |
| `query_extra_langs.intent` | "what other languages do you know" | `secondary_langs`, `no_secondary_langs` |
| `query_langs.intent` | "what languages do you know" | `current_lang`, `primary_lang`, `secondary_langs` |

[Language names](answers.md#language-names) gives the order of the answers to the language questions.

Each intent file holds more sentences. `(a|b)` means one of the words, and `[word]` means an optional word. This command prints the sentences of one intent:

```bash
cat locale/en-US/query_gpu.intent
```

## Languages

A row with a sentence is a locale that has intent files and dialog files. Each sentence is a line of `query_kernel_version.intent` of that locale. The skill has no files for a locale with "not supported".

| Locale | Say |
| :--- | :--- |
| pt-PT | "qual é o teu kernel" |
| pt-BR | "qual a versão do seu kernel" |
| es-CO | "Qué kernel tienes" |
| fr-FR | "quel noyau utilises-tu" |
| it-IT | "quale kernel hai" |
| de-DE | "welchen Kernel hast du" |
| nl-NL | "wat is je kernelversie" |
| da-DK | "hvad er din kerneversion" |
| kab | "d acu-t lqem n kernel-ik" |
| hi-IN | not supported |
| bn-IN | not supported |
| mwr | not supported |
| ca-ES | "quin nucli està instal·lat" |
| en-US | "what is your kernel version" |
| es-ES | "Qué kernel tienes" |
| eu-ES | "zein da zure kernel bertsioa" |
| fa-IR | "نسخه هسته ای شما چیست" |
| gl-ES | "que kernel tes" |
| oc-FR | "quin nucli as" |
| pl-PL | "jakie jądro masz" |
| ru-RU | "какое ядро у вас есть" |
| sv-SE | "vad är din kernelversion" |

In sv-SE, `locale/sv-SE/query_user_lang.blacklist` lists words that stop a match of `query_user_lang.intent`, for example "huvudspråk".

---
[Home](index.md) · [Next →](answers.md)
