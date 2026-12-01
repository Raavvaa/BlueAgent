# BlueAgent · verified technical release

Download the original project and its Git history from this distribution of the audited release. It includes the HTTP-defense sources, trained autoencoder, recorded experiments, staging repair, frozen website, screenshots and tests.

[Download this distribution as one ZIP](https://github.com/Raavvaa/BlueAgent/archive/refs/heads/distribution/history-2026-12-01.zip) · [Open the demonstration](https://blueagent-ravil-ismailov.eeewedfwef.chatgpt.site/) · [Research kit](https://github.com/Raavvaa/BlueAgent/tree/main/releases)

## Restore the original repository

In a new directory on a machine with Git and Python 3, paste this command. The Python script joins 30 bounded files using only the standard library. It checks each SHA-256 and the complete bundle before writing the output.

```sh
git clone --depth 1 --single-branch --branch distribution/history-2026-12-01 https://github.com/Raavvaa/BlueAgent.git blueagent-distribution &&
python blueagent-distribution/restore.py &&
git clone blueagent-distribution/BlueAgent-history.bundle BlueAgent-release &&
git -C BlueAgent-release fsck --full --strict &&
git -C BlueAgent-release rev-parse HEAD
```

If you downloaded the ZIP, extract it. From its directory run `python restore.py`, then `git clone BlueAgent-history.bundle ../BlueAgent-release`. Open the restored project's README for the tested installation commands.

| Release record | Value |
| --- | --- |
| Audited project commit | `123b307ae1e051d46740e6fdaae4eb33590513de` |
| Release tag in the restored project | `technical-audit-2026-12-01.1` |
| Preserved history | 58 reachable commits and 13 tags |
| Git bundle size | 43,065,199 bytes |
| Git bundle SHA-256 | `013678ae5d3a9bf3b05ee09e9acf2b76f262402cfe696153a83ba19f4d6d8fa0` |

The branch SHA identifies this download package. Restoring it makes the original project commit IDs and release tags available locally. The HTTP experiment and the deterministic staging-repair experiment have separate evidence under `docs/release-audit/` in the restored source. The website's motion scenes illustrate those experiments.

[Технический аудит на русском (PDF)](./BlueAgent-Audit-RU.pdf)
