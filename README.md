# BlueAgent

BlueAgent is an early-stage research project led by Ravil Ismailov. It investigates how a web service can keep serving ordinary visitors during a burst of requests and how a local repair can be verified before anyone relies on it.

[Interactive site](https://blueagent-ravil-ismailov.eeewedfwef.chatgpt.site/) · [Download the source and Git history](https://github.com/Raavvaa/BlueAgent/archive/refs/heads/distribution/history-2026-12-01.zip) · [Restore the project](https://github.com/Raavvaa/BlueAgent/tree/distribution/history-2026-12-01) · [Technical audit in Russian](https://github.com/Raavvaa/BlueAgent/blob/eb56c9bc250af361b114b5b28e31692db494b761/BlueAgent-Audit-RU.pdf)

![Cutaway of the server used to illustrate HTTP admission control](https://blueagent-ravil-ismailov.eeewedfwef.chatgpt.site/assets/inside-cover.jpg)

## Problem and research vision

An overloaded application still owes ordinary visitors a response. A protective rule can ease load while refusing a legitimate client. We measure both outcomes. A separate experiment asks whether a proposed change fixes its documented symptom and leaves the rest of the fixture working.

## Architecture

HTTP requests enter a local gateway. Outside the request path, a CPU autoencoder scores windows of client and route activity. A deterministic policy checks the scope and duration of a proposed restriction. Application-side receipts show which requests actually reached the handler. [Model](web_defense/model.py) · [Policy](web_defense/policy.py)

## HTTP Web Defense

The study compared common capacity limits, static rules, and static rules plus the trained detector. All three received the same scheduled requests. [Recorded traces and scenarios](https://blueagent-ravil-ismailov.eeewedfwef.chatgpt.site/orbit/) · [Three-arm summary](https://blueagent-ravil-ismailov.eeewedfwef.chatgpt.site/data/recorded-december.json)

| Recorded across 48 local runs | Common limits | Static | Static + model |
| --- | ---: | ---: | ---: |
| Ordinary actions completed | 619/630 | 630/630 | 629/630 |
| Requests admitted to the application | 1,107/1,194 | 1,048/1,194 | 922/1,194 |
| Recovery probes completed | 14/14 | 14/14 | 13/14 |

## Self-Healing

A deterministic advisor selected a reviewed configuration change for a staging copy. Its synthetic diagnostic route initially returned HTTP 200. After the change, a fixed replay received HTTP 404, both control routes returned 200 and rollback restored the original digest. No LLM inference ran in this scenario. [Recorded repair](https://blueagent-ravil-ismailov.eeewedfwef.chatgpt.site/data/self-healing-run.json) · [Walkthrough](https://blueagent-ravil-ismailov.eeewedfwef.chatgpt.site/casebook/)

## Installation and reproducibility

For a quick review on Python 3.11 or later, use the [small offline research kit](releases/README.md). For all source files, tests, raw results, website and original history, download the [verified distribution](https://github.com/Raavvaa/BlueAgent/tree/distribution/history-2026-12-01) and follow its restore command. The distribution README identifies the source commit and release tag, and its checksums allow you to verify the files and recover the original Git history. This GitHub landing branch contains selected modules. The distribution contains the complete Git checkout.

From the restored repository root:

```sh
python -m scripts.verify_release_evidence
python scripts/export_self_healing_evidence.py
python -m http.server 4173 --bind 127.0.0.1 --directory web/dist
```

Open `http://127.0.0.1:4173/`. Full installation, development dependencies and test commands are in the restored README.

## Verification and limitations

125 Python tests passed on each of three Python versions and 91 Node tests on each of two Node versions. The published site was checked against 347 build files. Its six films played and sought correctly in the viewer. The mobile checks used Chromium emulation. Physical iPhone Safari and Android Chrome remain untested.

The self-healing staging directory shares the host operating system. A legitimate recovery probe received HTTP 429 in the HTTP experiment. Neither experiment establishes protection against Internet-scale floods or independently audited production resilience. The archived [agent authorization study](https://blueagent-ravil-ismailov.eeewedfwef.chatgpt.site/research/agent-authorization/) has its own data and metrics.

## Roadmap

The next HTTP experiment calls for an independently collected workload, shared-client cases and a predeclared ordinary-service budget. The staging repair needs an additional control where diagnostics start disabled.

## Founder and contact

Ravil Ismailov initiated BlueAgent and leads its development. He is learning Python. Development of the code, synthetic data, tests, documentation and visual design received substantial AI assistance. The project uses the MIT license. [Project site](https://blueagent-ravil-ismailov.eeewedfwef.chatgpt.site/) · [Founder on GitHub](https://github.com/Raavvaa) · [License](LICENSE)
