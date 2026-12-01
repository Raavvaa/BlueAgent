# Reproduce the recorded experiments

[Download BlueAgent-Research-Kit.zip](../releases/BlueAgent-Research-Kit.zip?raw=1) (384,530 bytes). The copy served by the [public site](https://blueagent-ravil-ismailov.eeewedfwef.chatgpt.site/downloads/BlueAgent-Research-Kit.zip) has the same SHA-256 digest.

```text
5a5e2c47aa456c60fc87a0120e2d6577a390fac4d33c4fb10ed575c9f9b97507
```

From the repository root, with Python 3.11 or later:

```sh
python -m zipfile -e releases/BlueAgent-Research-Kit.zip extracted
cd extracted/BlueAgent-Research-Kit
python -B -S review.py
```

The review reads the recorded HTTP runs, model weights and staged repair receipt offline. The HTTP experiment compared ordinary request completion across 48 traces. The separate self-healing fixture used a deterministic advisor and verified a staging rollback. Its record contains no LLM inference. See `START_HERE.md`, `PROVENANCE.json` and `SHA256SUMS.json` inside the archive for the file selection, experiment limits and hashes.

The [model](../web_defense/model.py), [policy](../web_defense/policy.py), [repair advisor](../web_defense/self_healing/advisor.py) and [staging copy](../web_defense/self_healing/sandbox.py) can also be read online. Their paths and contents match the corresponding modules in audited source revision `5a3abc4b795997770bf70f6ca670682f59ed2c55`. This compact distribution includes selected modules for reading; use the ZIP for its self-contained commands. Full development-history publication is tracked separately.
