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
| Audited project commit | `5e7da548d025a969f3ca8821dbf4a873f96c4585` |
| Release tag in the restored project | `technical-audit-2026-12-01.2` |
| Preserved history | 61 reachable commits and 14 tags |
| Git bundle size | 43,069,749 bytes |
| Git bundle SHA-256 | `6b0ec6b7b068e3cbc9f793274a0eb5712360080248e8759e2a84ea06d07efaa1` |

The branch SHA identifies this download package. Restoring it makes the original project commit IDs and release tags available locally. The HTTP experiment and the deterministic staging-repair experiment have separate evidence under `docs/release-audit/` in the restored source. The website's motion scenes illustrate those experiments.

The r2 source includes the CI lint correction. The [Russian audit PDF](./BlueAgent-Audit-RU.pdf) describes the earlier audit and predates this correction. [Current run status](https://github.com/Raavvaa/BlueAgent/actions) · [Publication notes and earlier distributions](PUBLISH.md).

[Final technical audit in Russian](BlueAgent-Final-Audit-RU.pdf) · [Hosted verification run](https://github.com/Raavvaa/BlueAgent/actions/runs/46747202793) · [Anonymous restoration receipt](public-history-receipt.json)
