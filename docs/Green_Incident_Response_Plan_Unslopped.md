# Simulated Incident Response for Green Digital Infrastructure

## Week 2 Postgraduate Cybersecurity Assignment

**Scenario type:** Fictional tabletop exercise  
**Organization:** EcoCore Data Services  
**Incident ID:** ECO-IR-2026-017  
**Severity:** Critical

## 1. Executive Summary

EcoCore Data Services is a fictional green digital infrastructure provider using renewable electricity, smart energy monitoring, liquid-assisted cooling, virtualization and carbon-aware workload scheduling. In the simulation, a privileged remote-access credential is compromised through a simulated phishing event.

The attacker uses the credential to access management systems, alter cooling telemetry and carbon-aware scheduler policies, and encrypt selected management servers in a ransomware-like manner. The response team must contain the compromise without unnecessarily shutting down the facility or rebuilding unaffected hardware.

The exercise therefore treats cybersecurity and sustainability as related response constraints. Security-critical containment is not delayed to save energy, while unnecessary shutdowns, blanket rebuilds and premature hardware replacement are avoided.

## 2. Infrastructure Profile

The fictional environment contains:

- Identity and privileged remote access
- SOC/SIEM and endpoint monitoring
- Building-management and cooling telemetry
- Carbon-aware workload scheduler
- Virtualization cluster
- Backup and recovery platform
- Energy and power monitoring

The cooling system is treated as safety-critical. Carbon-aware scheduling is treated as security-sensitive because manipulated scheduling could move workloads into unsafe or high-carbon operating conditions.

## 3. Incident Scenario

At 08:05 the SOC receives an EDR alert for an unusual privileged login. The account belongs to a contractor who normally performs scheduled maintenance, so the successful authentication initially appears plausible.

At 08:18 identity and endpoint records show administrative commands outside the approved maintenance window. BMS telemetry reports unauthorized cooling-threshold changes, while the carbon-aware scheduler shows unapproved policy modifications.

At 08:32 the attacker attempts lateral movement. The incident commander selects micro-segmentation rather than a facility-wide shutdown. The compromised credential is revoked, active sessions are terminated and the management plane is isolated.

At 08:50 the team freezes automated workload migration because the scheduler can no longer be trusted.

At 09:35 persistence is identified on two management hosts. Persistence is removed, secrets are rotated and only confirmed affected systems are rebuilt.

At 11:20 clean orchestration configuration and backups are verified. Critical services are restored in dependency order.

At 13:10 security validation passes and carbon-aware scheduling is gradually restored for deferrable workloads.

## 4. Sustainability Challenges

The incident can increase environmental impact through:

- Emergency compute and storage consumption
- Additional network traffic during investigation and recovery
- Increased cooling demand
- Backup restoration and replication workload
- Possible equipment damage
- Unnecessary replacement of functioning hardware
- Extended operation outside normal carbon-aware scheduling

The response must therefore distinguish between energy savings that are safe to make and reductions that would weaken security or safety.

## 5. Risk Assessment

| Risk | Likelihood | Impact | Priority | Treatment |
|---|---|---|---|---|
| Privileged account misuse | High | Critical | Critical | Revoke credential, terminate sessions, enforce MFA |
| Cooling telemetry manipulation | Medium | Critical | Critical | Validate sensor/control integrity and keep safe cooling |
| Scheduler manipulation | Medium | High | High | Freeze automated migration until integrity is verified |
| Lateral movement | High | High | Critical | Micro-segmentation and management-plane isolation |
| Backup contamination | Medium | Critical | High | Verify restore points before recovery |
| Unnecessary hardware replacement | Medium | Medium | Medium | Targeted rebuild and repair/reuse |
| Recovery energy spike | High | Medium | High | Track emergency energy use and prioritize efficient recovery |

## 6. Incident Response Plan

### Detection

Review EDR, identity and SIEM alerts. Correlate privileged authentication with endpoint activity, BMS telemetry and scheduler changes.

### Analysis

Confirm that administrative activity is unauthorized. Identify affected accounts, hosts, sessions, management interfaces and configuration changes. Preserve relevant evidence before destructive remediation.

### Containment

Revoke the compromised credential and terminate active sessions. Isolate the management plane using micro-segmentation. Freeze carbon-aware workload migration. Keep safety-critical cooling operational.

### Eradication

Remove persistence, rotate secrets and rebuild only confirmed affected management systems. Avoid a blanket rebuild when evidence does not justify it.

### Recovery

Verify clean backups and orchestration configuration. Restore identity, monitoring, orchestration and other critical services in dependency order. Validate cooling telemetry. Restore carbon-aware scheduling only after security validation.

### Post-Incident

Document the root cause, response decisions, recovery resource use and control gaps. Update access control, monitoring, segmentation, backup validation and incident-response procedures.

## 7. Sustainable Recovery Strategy

The preferred recovery strategy is targeted rather than destructive. The team should:

1. Preserve evidence.
2. Isolate compromised management components.
3. Maintain safe cooling.
4. Rebuild only confirmed affected systems.
5. Reuse functioning hardware.
6. Restore clean configurations and validated backups.
7. Measure emergency energy use.
8. Resume carbon-aware scheduling after integrity verification.

A security control is not removed simply because it consumes energy. Sustainability improvements are applied where they do not compromise containment, evidence or safety.

## 8. Resource Management

The incident commander controls:

- Security analysts and incident responders
- Infrastructure and virtualization administrators
- Facilities/BMS personnel
- Backup and recovery personnel
- Hardware and replacement inventory
- Compute, storage and network capacity
- Evidence storage
- Energy and carbon monitoring data

Resources are prioritized by safety, security impact, recovery dependency and avoidable environmental cost.

## 9. Alternative Strategies

### Strategy A — Facility-wide shutdown

This provides strong isolation but can create avoidable operational disruption, recovery energy use and cooling risks. It is reserved for situations where targeted containment cannot protect the facility.

### Strategy B — Full rebuild

A full rebuild can simplify trust restoration but wastes resources if unaffected systems are rebuilt unnecessarily. Targeted rebuild is preferred when scope is known.

### Strategy C — Restore everything immediately

Rapid restoration reduces downtime but can reintroduce compromised configuration or persistence. Recovery should instead follow dependency and integrity checks.

### Strategy D — Keep carbon-aware scheduling active

This is unsafe while scheduler integrity is uncertain. The simulation therefore freezes automated workload movement and resumes it only after validation.

## 10. Post-Incident Analysis

The simulated root cause is credential compromise through phishing combined with excessive privilege and insufficiently strong change validation around management systems.

Contributing weaknesses include:

- Privileged remote access exposed to credential theft
- Administrative activity not sufficiently constrained by maintenance windows
- Coupling between security-sensitive management systems and sustainability automation
- Insufficient separation of BMS and orchestration control paths
- Recovery decisions that require explicit sustainability guardrails

The incident shows that a green infrastructure can introduce additional cyber dependencies. Energy optimization systems must therefore be treated as part of the security boundary.

## 11. Lessons Learned

1. Privileged credentials require stronger authentication and monitoring.
2. Maintenance-window deviations should generate high-confidence alerts.
3. BMS and scheduler interfaces need strict segmentation and authorization.
4. Carbon-aware automation must have safe failure modes.
5. Recovery planning should include energy and material considerations.
6. Evidence preservation must remain a priority even when it increases temporary resource consumption.
7. Sustainable recovery is best achieved through selective, validated actions rather than weakened security.

## 12. Recommendations

- Enforce phishing-resistant MFA for privileged remote access.
- Apply least privilege and time-bound administrative access.
- Segment BMS, identity, orchestration and workload-management networks.
- Log and alert on changes to cooling and scheduler policies.
- Maintain immutable or otherwise protected backups.
- Test restoration procedures regularly.
- Add energy/resource-impact fields to incident records.
- Maintain repair/reuse procedures before purchasing replacement hardware.
- Define recovery guardrails for safety-critical systems.
- Include sustainability considerations in incident-response exercises.

## 13. Recovery Impact Calculation

The simulation includes an illustrative calculation:

- Baseline energy: 1,000 kWh
- Emergency recovery energy: 1,350 kWh
- Assumed grid intensity: 180 gCO2e/kWh
- Excess energy: 350 kWh
- Illustrative excess operational emissions: 63 kgCO2e

These values are exercise assumptions and are not presented as audited measurements.

## 14. Academic References

1. NIST, *Incident Response Recommendations and Considerations for Cybersecurity Risk Management: A CSF 2.0 Community Profile*, SP 800-61 Rev. 3, 2025.
2. NIST, *The NIST Cybersecurity Framework (CSF) 2.0*, 2024.
3. ISO/IEC 27035-1:2023, *Information technology — Information security incident management — Part 1: Principles and process*.
4. ISO/IEC 27035-2:2023, *Information technology — Information security incident management — Part 2: Guidelines to plan and prepare for incident response*.
5. ISO/IEC 27001:2022, *Information security, cybersecurity and privacy protection — Information security management systems — Requirements*.
6. U.S. Department of Energy, Better Buildings, Data Center Energy Efficiency resources.

## 15. Exercise Boundary

This is a fictional academic simulation. It does not claim a real breach, real organization, real facility measurements or real environmental damage. The Python module in this repository models response decisions and calculations only; it performs no destructive or operational security action.
