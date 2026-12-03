from src.incident_simulation import recovery_impact, run_exercise


def test_exercise_contains_required_response_phases():
    phases = [event["phase"] for event in run_exercise()["timeline"]]
    assert phases == [
        "Detection",
        "Analysis",
        "Containment",
        "Containment",
        "Eradication",
        "Recovery",
        "Recovery",
        "Post-Incident",
    ]


def test_recovery_impact():
    result = recovery_impact(1000, 1350, 180)
    assert result["excess_kwh"] == 350
    assert result["excess_operational_kgco2e"] == 63.0


def test_security_non_degradation_guardrail():
    guardrails = run_exercise()["guardrails"]
    assert any("never delayed" in item for item in guardrails)
