# System Diagnostics
<!-- agent-hint
covers: what the skill answers, how to install it, the first sentences to say and the configuration keys that change the answers.
source: __init__.py, locale/en-US/, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) skill answers spoken questions about the device that runs it. It reports the kernel, the GPU, the CPU and memory load, the disk space, the uptime, the ovos-core version, the location and the languages.

## Install

```bash
uv pip install --prerelease=allow ovos-skill-diagnostics
```

Use `--prerelease=allow` because the stable release on PyPI does not have the disk space, uptime and ovos-core version questions.

Run the command in the environment that runs OpenVoiceOS, then restart OpenVoiceOS. The skill ID is `ovos-skill-diagnostics.openvoiceos`. To stop the load of the skill, add this ID to `skills.blacklisted_skills` in `mycroft.conf`.

## What to say

| You say | It reports | It answers |
| :--- | :--- | :--- |
| "what is your kernel version" | the operating system name and the kernel version | "I am running on {os_info}" |
| "do you have a gpu" | the result of the GPU check | "yes I have a G P U" or "No, I don't have a G P U" |
| "what is your cpu usage" | the CPU load | "I am using {cpu} per cent of my CPU" |
| "how much memory are you using" | the memory load, then the available memory | "Current memory usage is {memory} percent", then "{memory} available out of {total}" |
| "how much disk space is left" | the free space on the file system of `/` | "you have {free} free of {total} total" or "{free} free out of {total}" |
| "tell me your uptime" | the time since the machine started | "I have been running for {uptime}" or "up for {uptime}" |
| "where am i" | your city | "Your location is {location}" |
| "what languages do you know" | the configured languages | "My primary language is {lang}" |

In other languages, say for example "qual é o teu kernel" (pt-PT), "Qué kernel tienes" (es-CO) or "welchen Kernel hast du" (de-DE).

In Persian, Polish, Russian and Swedish, a question that must name a language gives an error (issue [#105](https://github.com/OpenVoiceOS/ovos-skill-diagnostics/issues/105)). See [Language names](docs/answers.md#language-names).

## Settings

The skill has no settings of its own. These `mycroft.conf` keys change its answers. The defaults are in [`mycroft.conf` of ovos-config](https://github.com/OpenVoiceOS/ovos-config/blob/dev/ovos_config/mycroft.conf).

| Key | Default | Effect |
| :--- | :--- | :--- |
| `lang` | `"en-US"` | The primary language that the skill names. |
| `secondary_langs` | `[]` | The extra languages that the skill names. |
| `location.city.name` | `"Lawrence"` | The city that the two location questions speak. For an exception, see [Locations](docs/answers.md#locations). |

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Voice commands](docs/voice-commands.md) | Each intent, its dialog files and the languages. |
| [Where the answers come from](docs/answers.md) | The source of each value and the limits. |

The [technical manual](https://openvoiceos.github.io/beta-technical-manual/skill-manager/) explains how OpenVoiceOS loads a skill and how `skills.blacklisted_skills` stops one.

## Credits

This plugin was developed by [TigreGotico](https://tigregotico.pt) for OpenVoiceOS under the [ILENIA](https://proyectoilenia.es) project.

<img src="img.png" width="128"/>

> This skill was funded by the Ministerio para la Transformación Digital y de la Función Pública and Plan de Recuperación, Transformación y Resiliencia, and by the EU NextGenerationEU program, within the [ILENIA](https://proyectoilenia.es) project, reference 2022/TL22/00215337.

## License

[Apache-2.0](LICENSE)
