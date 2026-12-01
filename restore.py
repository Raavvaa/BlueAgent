"""Restore and verify BlueAgent's original Git bundle from the local distribution."""
import hashlib
import json
import os
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NAME = "BlueAgent-history.bundle"
EXPECTED_SIZE = 43_069_749
EXPECTED_SHA256 = "6b0ec6b7b068e3cbc9f793274a0eb5712360080248e8759e2a84ea06d07efaa1"


def main():
    manifest = json.loads((ROOT / "manifest.json").read_text("utf-8"))
    entries = manifest["parts"]
    if len(entries) != 30 or manifest["sha256"] != EXPECTED_SHA256:
        raise SystemExit("Unexpected manifest. Use the original distribution.")
    output = ROOT / NAME
    if output.exists():
        raise SystemExit(f"{NAME} already exists. Choose a fresh directory.")
    digest = hashlib.sha256()
    written = 0
    with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
        candidate = Path(temporary) / NAME
        with candidate.open("xb") as staging:
            for i, entry in enumerate(entries):
                name = f"parts/history.{i:02d}"
                expected_size = min(1_440_000, EXPECTED_SIZE - written)
                with (ROOT / name).open("rb") as part:
                    data = part.read(expected_size + 1)
                if (name != entry["file"] or len(data) != expected_size
                        or len(data) != entry["bytes"]
                        or hashlib.sha256(data).hexdigest() != entry["sha256"]):
                    raise SystemExit(f"Part verification failed for {name}.")
                staging.write(data)
                digest.update(data)
                written += len(data)
        if written != EXPECTED_SIZE or digest.hexdigest() != EXPECTED_SHA256:
            raise SystemExit("Bundle verification failed.")
        os.link(candidate, output)
    print(f"{digest.hexdigest()}  {output.name}")


if __name__ == "__main__":
    main()
