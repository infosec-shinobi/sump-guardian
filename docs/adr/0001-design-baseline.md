# ADR 0001 — Design baseline

Status: accepted for planning and simulator; hardware compatibility pending.

1. No actuation: no switches, relays, pump commands, induced cycles, water injection, float overrides or altered protection. Read-only observation is a hard boundary.
2. Existing OEM controls and independent audible high-water alarm stay separate from Sump Guardian.
3. Local-first ESP32/ESPHome candidate with Prometheus/Grafana; optional central service for evidence. Do not mandate cloud or Home Assistant.
4. Historic evidence does not establish present readiness. Represent no observations, missing sensors and ambiguous overlapping activity explicitly.
5. One node per pit, approved non-invasive/OEM sensing preferred. Physical implementation requires actual equipment compatibility.
6. Automated synthetic validation is distinct from natural real-world cycle observation; never fabricate or conflate them.
7. Store secrets and home-specific data outside the public repository. Synthetic data is permanently labeled and must not enter live assurance records.
8. Initial simulator uses Python 3.13+ standard library, with CI on 3.13 and 3.14. No dependencies until justified.

Consequences: some backup pumps may remain unverified indefinitely; the project cannot promise flood prevention. Actual hardware validation and license/name clearance remain outstanding.
