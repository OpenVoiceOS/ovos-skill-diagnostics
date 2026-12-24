# Where the answers come from
<!-- agent-hint
covers: the call behind each value, the form of the numbers and the limits of each answer.
source: __init__.py, test/unittests/test_spoken_percent.py, test/end2end/test_effect_spoken_percent.py, test/unittests/test_new_handlers.py
generated: no
verify: python3 docs/check_examples.py
see: voice-commands.md
-->

This page says where each value comes from and what its limits are. The device values come from the machine that runs the skill. A HiveMind satellite that asks gets the values of that machine, not its own.

## Sources

| Value | Source |
| :--- | :--- |
| Operating system and kernel | `platform.system()` and `platform.release()`. The skill cuts the release at the first `-`. |
| GPU | `torch.cuda.is_available()`, else the `nvidia-smi` command. |
| CPU load | `psutil.cpu_percent()` |
| Memory load, available and total | `psutil.virtual_memory()` |
| Disk space, free and total | `psutil.disk_usage('/')` |
| Uptime | The time since `psutil.boot_time()`, in words from `nice_duration` of `ovos_date_parser`. |
| ovos-core version | `ovos_core.version` |
| Your city | `self.location_pretty` |
| City of the device | `location.city.name` of the configuration |
| Language names | `pronounce_lang` of `ovos_lang_parser` |

## GPU

The skill imports `torch` and asks `torch.cuda.is_available()`. When the import fails, the skill runs `nvidia-smi`. If the command ends with no error, the answer is yes. `torch` is not a dependency of the skill.

- A `torch` with no GPU support gives "no", also on a machine with an NVIDIA card. The skill does not run `nvidia-smi` then (issue [#108](https://github.com/OpenVoiceOS/ovos-skill-diagnostics/issues/108)).
- Without `torch`, only `nvidia-smi` can give "yes".

## CPU load

The skill calls `psutil.cpu_percent()` with no interval. `psutil` then gives the load since the previous call on the same thread. The `psutil` documentation says that the value of a first call has no meaning. So an answer can be zero (issue [#107](https://github.com/OpenVoiceOS/ovos-skill-diagnostics/issues/107)).

## Numbers and units

`numtag` writes the CPU load and the memory load in words. When `numtag` cannot write a value, the sentence holds the digits. These rows come from the tests:

| Locale | Value | Spoken number |
| :--- | :--- | :--- |
| en-US | 99.9 | ninety-nine point nine |
| fa-IR | 3.0 | سه |
| kab | 3.0 | tlata |
| kab | 99.9 | 99.9 |

In Kabyle, a CPU load or a memory load with a decimal keeps its digits (issue [#99](https://github.com/OpenVoiceOS/ovos-skill-diagnostics/issues/99)).

A memory size or a disk size is digits with one decimal, and a binary unit: Bytes, Kibibytes, Mebibytes, Gibibytes, Tebibytes, Pebibytes, Exbibytes, Zebibytes or Yobibytes. The unit names are in English in every locale (issue [#106](https://github.com/OpenVoiceOS/ovos-skill-diagnostics/issues/106)).

With 1 GiB free on a disk of 10 GiB, one of the two en-US answers is:

```text
you have 1.0 Gibibyte free of 10.0 Gibibytes total
```

## Uptime and version

The uptime is the time since the machine started. It is not the time since OpenVoiceOS started.

The version has three numbers, with no alpha suffix. The skill imports `ovos_core` for this question only, and `ovos-core` is not a dependency of the skill. Without `ovos-core` in the same environment, the question gives an error.

## Locations

"where are you" reads `location.city.name` from the configuration. "where am i" reads `self.location_pretty` of [ovos-workshop](https://github.com/OpenVoiceOS/ovos-workshop), which takes the city from the session.

[ovos-bus-client](https://github.com/OpenVoiceOS/ovos-bus-client) 2.11.3a1 and later builds that city from the configuration of the device, not from the session. So the two questions speak the same city, and the location of a satellite does not change it. An earlier ovos-bus-client takes the city from the location of the session, when the session carries one. With no location in your configuration, the city is the default of `ovos-config`, Lawrence.

## Language names

The skill uses three values:

- The language of the request. It comes from the bus message of the request.
- The primary language, from `lang` in `mycroft.conf`.
- The extra languages, from `secondary_langs`, without the primary language.

"what languages do you know" first says the language of the request, if it is not the primary language. It then says the primary language. It then says the extra languages, if there are some.

The skill speaks each name in the language of the request. `ovos_lang_parser` has no word list that is near Persian, Polish, Russian or Swedish, and `pronounce_lang` then raises `ValueError`. In fa-IR, pl-PL, ru-RU and sv-SE, a question that must name a language gives the error message of ovos-workshop (issue [#105](https://github.com/OpenVoiceOS/ovos-skill-diagnostics/issues/105)). The question about extra languages still answers when you have none, because it names no language.

## Load and connectivity

The handlers make no network request. The skill declares no runtime requirements, so the default of `ovos-workshop` applies: network and internet before the load. This default has an effect only when `skills.use_deferred_loading` is `true` in `mycroft.conf`. The skill then loads after the internet connection.

---
[← Prev](voice-commands.md) · [Home](index.md)
