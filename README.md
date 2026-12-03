# Simulated Incident Response for Green Digital Infrastructure

Standalone Week 2 postgraduate cybersecurity tabletop exercise. The scenario is fictional and combines incident response with sustainability-aware containment and recovery.

## Run

```bash
PYTHONPATH="$PWD" python -m src.incident_simulation
PYTHONPATH="$PWD" pytest -q
```

## Scope

The project models detection, analysis, containment, eradication, recovery and post-incident review for a fictional green data-centre environment. It does not attack systems, deploy ransomware, manipulate BMS equipment or perform destructive actions.

## Structure

- `Green_Incident_Response_Plan_Unslopped.docx` — full assignment report
- `src/incident_simulation.py` — executable tabletop simulation
- `tests/test_incident_simulation.py` — validation tests
- `evidence/` — timeline and recovery-impact evidence templates

## Scenario

EcoCore Data Services (fictional) experiences a privileged credential compromise followed by ransomware-like encryption of selected management systems and unauthorized changes to cooling telemetry and carbon-aware workload scheduling.

Sustainability guardrails include keeping safety-critical cooling available, using targeted isolation, rebuilding only confirmed affected systems, preserving evidence, and restoring carbon-aware scheduling only after integrity verification.

Energy/carbon figures in the exercise are illustrative calculations, not audited measurements.

## Academic basis

The report uses NIST SP 800-61 Rev. 3, NIST CSF 2.0, ISO/IEC 27035-1, ISO/IEC 27035-2 and ISO/IEC 27001 as recognized reference points.
