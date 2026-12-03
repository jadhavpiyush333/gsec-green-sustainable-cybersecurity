"""Standalone tabletop simulation for a green digital infrastructure incident."""
from dataclasses import dataclass, asdict
from typing import Any


@dataclass(frozen=True)
class Event:
    time: str
    phase: str
    action: str
    rationale: str


SCENARIO = {
    "organization": "EcoCore Data Services",
    "incident_id": "ECO-IR-2026-017",
    "severity": "Critical",
    "initial_access": "Compromised privileged remote-access credential obtained through simulated phishing.",
    "primary_impacts": [
        "Ransomware-like encryption of selected management servers",
        "Unauthorized cooling telemetry changes",
        "Unauthorized carbon-aware scheduling policy changes",
    ],
}


def timeline() -> list[dict[str, str]]:
    events = [
        Event("08:05", "Detection", "Review an EDR alert for an unusual privileged login.",
              "The account is privileged and the source is outside the expected maintenance pattern."),
        Event("08:18", "Analysis", "Correlate identity, endpoint, BMS and scheduler telemetry.",
              "Administrative activity occurred outside the approved maintenance window."),
        Event("08:32", "Containment", "Revoke the compromised credential, terminate active sessions and isolate the management plane.",
              "Micro-segmentation limits lateral movement without unnecessarily shutting down the facility."),
        Event("08:50", "Containment", "Freeze automated carbon-aware workload migration.",
              "An attacker-controlled scheduler cannot be trusted to make safe workload-placement decisions."),
        Event("09:35", "Eradication", "Remove persistence, rotate secrets and rebuild only confirmed affected management hosts.",
              "Targeted recovery reduces unnecessary compute, storage and hardware use."),
        Event("11:20", "Recovery", "Verify clean orchestration configuration and backups, then restore critical services in dependency order.",
              "Cooling monitoring and management integrity must be established before normal scheduling resumes."),
        Event("13:10", "Recovery", "Restore carbon-aware scheduling gradually for deferrable workloads.",
              "Security validation has passed and workload movement can resume under controlled conditions."),
        Event("14:00", "Post-Incident", "Record lessons learned, recovery resource use and control improvements.",
              "The response should improve both security resilience and sustainable recovery planning."),
    ]
    return [asdict(event) for event in events]


def response_plan() -> dict[str, list[str]]:
    return {
        "Detection": [
            "Review EDR and identity alerts.",
            "Correlate privileged authentication with BMS and scheduler changes.",
        ],
        "Analysis": [
            "Confirm unauthorized administrative activity.",
            "Identify affected hosts, accounts, sessions and management interfaces.",
        ],
        "Containment": [
            "Revoke compromised credentials and terminate active sessions.",
            "Use micro-segmentation and freeze untrusted workload migration.",
            "Keep safety-critical cooling available.",
        ],
        "Eradication": [
            "Remove persistence.",
            "Rotate secrets and rebuild only confirmed affected systems.",
        ],
        "Recovery": [
            "Validate backups and clean configurations.",
            "Restore critical services in dependency order.",
            "Resume carbon-aware scheduling only after integrity checks.",
        ],
        "Post-Incident": [
            "Document root cause, decisions, resource use and lessons learned.",
            "Update access control, monitoring, segmentation and recovery procedures.",
        ],
    }


def recovery_impact(baseline_kwh: float, emergency_kwh: float, grid_gco2_kwh: float) -> dict[str, float]:
    """Calculate illustrative excess energy use and operational emissions."""
    if baseline_kwh < 0 or emergency_kwh < 0 or grid_gco2_kwh < 0:
        raise ValueError("Energy and emissions factors must be non-negative.")
    excess_kwh = emergency_kwh - baseline_kwh
    excess_operational_kgco2e = excess_kwh * grid_gco2_kwh / 1000.0
    return {
        "baseline_kwh": baseline_kwh,
        "emergency_kwh": emergency_kwh,
        "excess_kwh": excess_kwh,
        "grid_gco2_per_kwh": grid_gco2_kwh,
        "excess_operational_kgco2e": excess_operational_kgco2e,
    }


def run_exercise() -> dict[str, Any]:
    return {
        "scenario": SCENARIO,
        "timeline": timeline(),
        "response_plan": response_plan(),
        "guardrails": [
            "Security-critical containment is never delayed for carbon optimization.",
            "Safety-critical cooling remains available throughout the exercise.",
            "Evidence preservation takes precedence over convenience-based energy reduction.",
            "Carbon-aware scheduling resumes only after integrity verification.",
            "Repair and reuse are preferred over unnecessary hardware replacement.",
        ],
        "recovery_impact_example": recovery_impact(1000, 1350, 180),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(run_exercise(), indent=2))
