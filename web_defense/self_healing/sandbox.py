"""One-file sandbox patching with preimage checks and reversible evidence."""

from __future__ import annotations

import difflib
import hashlib
import os
import re
from dataclasses import asdict, dataclass
from pathlib import Path

from .advisor import RemediationProposal


@dataclass(frozen=True)
class PatchResult:
    target: str
    before_sha256: str
    after_sha256: str
    diff: str
    applied: bool


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def apply_reviewed_patch(source: Path, sandbox: Path, proposal: RemediationProposal) -> tuple[Path, PatchResult, bytes]:
    if (
        proposal.decision != "REMEDIATE_IN_SANDBOX"
        or proposal.proposal_id != "BA-FIX-001"
        or proposal.target_file != "vulnerable_app.py"
        or proposal.advisor_engine != "blueai-evidence-planner-v1"
        or proposal.before_line != "DEBUG_ROUTE_ENABLED = True"
        or proposal.after_line != "DEBUG_ROUTE_ENABLED = False"
        or proposal.evidence_refs != ("E-DEBUG-ROUTE-01", "E-DEBUG-ROUTE-02")
        or re.fullmatch(r"[0-9a-f]{64}", proposal.expected_source_sha256) is None
    ):
        raise ValueError("proposal_not_authorised_for_patch")
    if sandbox.is_symlink() or not sandbox.is_dir() or source.is_symlink():
        raise ValueError("sandbox_or_source_not_trusted")
    sandbox = sandbox.resolve()
    source = source.resolve()
    if source.name != "vulnerable_app.py" or source.parent == sandbox:
        raise ValueError("invalid_patch_source")
    original = source.read_bytes()
    if sha256(original) != proposal.expected_source_sha256:
        raise ValueError("source_preimage_hash_mismatch")
    before = (proposal.before_line + "\n").encode()
    after = (proposal.after_line + "\n").encode()
    if original.count(before) != 1:
        raise ValueError("patch_preimage_not_unique")
    patched = original.replace(before, after, 1)
    target = sandbox / "vulnerable_app.py"
    if target.exists() or target.is_symlink():
        raise ValueError("sandbox_target_already_exists")
    temporary = sandbox / ".vulnerable_app.py.tmp"
    fd = os.open(temporary, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    with os.fdopen(fd, "wb") as handle:
        handle.write(patched)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(temporary, target)
    diff = "".join(
        difflib.unified_diff(
            original.decode().splitlines(keepends=True),
            patched.decode().splitlines(keepends=True),
            fromfile="vulnerable_app.py (before)",
            tofile="vulnerable_app.py (sandbox after)",
        )
    )
    return target, PatchResult(
        target="sandbox/vulnerable_app.py",
        before_sha256=sha256(original),
        after_sha256=sha256(patched),
        diff=diff,
        applied=True,
    ), original


def rollback_sandbox_patch(target: Path, original: bytes) -> dict:
    if target.name != "vulnerable_app.py" or target.is_symlink() or not target.is_file():
        raise ValueError("rollback_target_not_sandbox_fixture")
    current = target.read_bytes()
    if current.count(b"DEBUG_ROUTE_ENABLED = False\n") != 1:
        raise ValueError("rollback_preimage_not_unique")
    temporary = target.with_name(".vulnerable_app.py.rollback")
    fd = os.open(temporary, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    with os.fdopen(fd, "wb") as handle:
        handle.write(original)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(temporary, target)
    restored = target.read_bytes()
    return {
        "restored": sha256(restored) == sha256(original),
        "restored_sha256": sha256(restored),
        "before_sha256": sha256(original),
    }


def patch_to_dict(result: PatchResult) -> dict:
    return asdict(result)
