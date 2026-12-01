"""Deterministic BlueAI remediation advisor.

This is an evidence-bound rule planner, not a generative LLM. It proposes only
one reviewed patch for one known fixture finding.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass

from .audit import Finding


@dataclass(frozen=True)
class RemediationProposal:
    proposal_id: str
    decision: str
    summary: str
    rationale: str
    target_file: str
    expected_source_sha256: str
    before_line: str
    after_line: str
    evidence_refs: tuple[str, ...]
    advisor_engine: str
    llm_inference: str


class BlueAIAdvisor:
    """Map verified fixture evidence to a fixed, bounded remediation."""

    def analyze(self, finding: Finding | None) -> RemediationProposal:
        if finding is None:
            return RemediationProposal(
                proposal_id="BA-REVIEW-000",
                decision="REVIEW",
                summary="No verified finding; no patch proposed",
                rationale="The required source and HTTP evidence were not both present.",
                target_file="",
                expected_source_sha256="",
                before_line="",
                after_line="",
                evidence_refs=(),
                advisor_engine="blueai-evidence-planner-v1",
                llm_inference="NOT_RUN",
            )
        refs = {item.get("ref") for item in finding.evidence}
        if (
            finding.finding_id != "BA-SH-001"
            or finding.endpoint != "/debug/config"
            or finding.cwe != "CWE-200"
            or not {"E-DEBUG-ROUTE-01", "E-DEBUG-ROUTE-02"}.issubset(refs)
        ):
            return RemediationProposal(
                proposal_id="BA-REVIEW-001",
                decision="REVIEW",
                summary="Finding is outside the reviewed remediation catalogue",
                rationale="BlueAI will not invent a patch for an unrecognised finding.",
                target_file="",
                expected_source_sha256="",
                before_line="",
                after_line="",
                evidence_refs=tuple(sorted(ref for ref in refs if isinstance(ref, str))),
                advisor_engine="blueai-evidence-planner-v1",
                llm_inference="NOT_RUN",
            )
        return RemediationProposal(
            proposal_id="BA-FIX-001",
            decision="REMEDIATE_IN_SANDBOX",
            summary="Disable the public diagnostic endpoint in the isolated fixture",
            rationale=(
                "The source enables the diagnostic route and a loopback probe received HTTP 200 "
                "with the synthetic configuration marker. Disabling the route removes the exposed "
                "surface while keeping the public health endpoint available."
            ),
            target_file="vulnerable_app.py",
            expected_source_sha256=finding.source_sha256,
            before_line="DEBUG_ROUTE_ENABLED = True",
            after_line="DEBUG_ROUTE_ENABLED = False",
            evidence_refs=("E-DEBUG-ROUTE-01", "E-DEBUG-ROUTE-02"),
            advisor_engine="blueai-evidence-planner-v1",
            llm_inference="NOT_RUN",
        )


def proposal_to_dict(proposal: RemediationProposal) -> dict:
    return asdict(proposal)
