# Sump Guardian — Implementation Roadmap
**Version 0.1 | Proposed | 2026-12-29**

## Delivery approach

Build in increments: documented gates, version-controlled decisions, regression tests, validation backlog, and a handoff after each increment. The initial deliverable is a single-pit monitoring prototype. The final goal is a reliable two-pit deployment with no pump control and no induced pump tests.

| ID | Work package | Deliverable / exit condition |
|---|---|---|
| SG00 | Discovery and baseline | Equipment inventory, model manuals, geometry, risk review, compatible alarm/sensors shortlist. No purchases before compatibility review. |
| SG01 | Repository foundation | README, architecture/ADRs, roadmap, validation backlog, issue templates, development workflow, simulator fixtures; initial CI. |
| SG02 | Bench node | ESP32 low-voltage firmware and simulated signals; metrics endpoint; no command/actuation path. Verify reboots, lost sensor, stale state. |
| SG03 | Primary motor sensing | Safely approved read-only AC detection selected and fitted to pilot pit; observed real natural motor events matched without modifying pump circuit. |
| SG04 | Pit water level and high-water alarm | Calibrated depth sensing; independent local alarm verified by manufacturer-approved procedure; no interference with floats or cover. |
| SG05 | Evidence and analytics | Deterministic cycle engine, journal, schema version; tests for outcomes, overlap, loss and restart; real naturally occurring primary cycle pending weather. |
| SG06 | Backup and electrical status | Compatible backup motor/charger/battery/power status when supported; tests via synthetic input; natural backup event remains a documented acceptance item. |
| SG07 | Grafana and notifications | Overview and per-pit dashboards, rule tests, health/missing-data alerts, notification routing and independent local alarm confirmation. |
| SG08 | Second pit deployment | Replicate only after pilot gates; calibrate independently; compare behavior; simulate node outage independently. |
| SG09 | Operational hardening | UPS coverage, network isolation, restores, firmware rollback, docs and seasonal review. Publish v1.0 when operational gates satisfied, with separate outstanding real-world evidence explicitly visible. |

## First build: SG00

Gather photographs without touching live electrical equipment or lifting floats: view of each pit, cover, pump nameplates if safely accessible, wall outlet/circuit, controller nameplate/status panel and battery label. Gather the following.

| Item | Sump 1 | Sump 2 |
|---|---|---|
| Primary make/model/HP | TBD | TBD |
| Primary float type (integral/piggyback/other) | TBD | TBD |
| Backup brand/model/controller | TBD | TBD |
| Battery voltage, chemistry, age, OEM approval | TBD | TBD |
| Pit internal diameter/depth/cover type | TBD | TBD |
| Normal low water depth and approximate on/off heights | TBD (observe naturally) | TBD |
| High-water alarm existing? battery-backed? | TBD | TBD |
| OEM monitoring/status output documentation | TBD | TBD |
| Wi-Fi/Ethernet strength/availability | TBD | TBD |
| Power and UPS options for independent sensors | TBD | TBD |
| Existing check valve/discharge configuration | TBD | TBD |

Do not access energized equipment in wet conditions. A photo of accessible labels is enough for initial design. Confirm equipment horsepower and battery-backup configuration for each pit.

## Provisional cost envelope (USD; estimates, not verified quotes)

| Category | Per pit |
|---|---:|
| ESP32 node, low-voltage PSU, enclosure and mounting | $25–60 |
| Suitable AC sensing solution | $25–100+ |
| Backup monitoring interface | $10–60+ |
| Depth sensor | $20–80+ |
| Independent high-water alarm if absent | $20–70+ |
| Battery/charger and power status interface | $15–70+ |
| Ambient/leak sensor (optional) | $10–30 |
| **Full parts planning range** | **$125–470+** |

Two pits: approximately $250–940+ if both need all categories. Approved commercial sensing devices or electrician/installer labor may increase costs. Reuse existing alarms, UPS, networking and server hardware if suitable. Pilot can start on a bench with node, enclosure and simulated signals; purchase actual sensors after SG00 compatibility review. No shopping cart or installation approval yet.

## Proposed repository layout

```
sump-guardian/
  README.md
  ROADMAP.md
  docs/
    architecture.md
    branding.md
    safety.md
    hardware-discovery.md
    calibration.md
    validation-todo.md
    development-handoff.md
    session-log.md
    adr/
  firmware/
    esphome/
  service/
    cycle_engine/
    schemas/
  simulator/
    fixtures/
  deployment/
    compose.yaml
    prometheus/
    grafana/
    alerts/
  tests/
  .github/workflows/
```

The repository is established. The structure above is a target as implementation progresses. Public visibility is not an open-source license; license selection is deferred. Keep installation-specific private data out of the repository.

## Initial decision records

- ADR-001: No pump actuation, no water addition, no forced testing at any stage.
- ADR-002: Independent alarm and OEM control path are outside monitoring system.
- ADR-003: Local-first ESP32 / ESPHome pilot with existing Prometheus + Grafana.
- ADR-004: Evidence status and present health are different; unknown is explicit.
- ADR-005: One node per pit; prefer safe existing OEM interfaces and listed monitoring hardware.
- ADR-006: Simulated validation plus natural operation observation; outstanding physical evidence remains visible.
- ADR-007: No passwords/tokens in Git, no exposed IoT web endpoints.

## Acceptance matrix

| Case | Method | Expected |
|---|---|---|
| Normal observed pump cycle | Synthetic fixture, then naturally occurring operation | Verified only if valid motor + level evidence; duration/counter recorded. |
| Motor only or missing depth | Fixture | Motor observed, no claim of successful pumping. |
| Both pumps operate | Fixture | Combined pit response, neither independently verified. |
| No recent run | Fixture | Advisory/stale evidence; no fault based on inactivity alone. |
| Elevated water/failed pumping scenario | Fixture | Critical/high warning according to rules; no real water introduced. |
| Sensor stale/stuck/implausible | Fixture / isolated bench | Degraded coverage, no fabricated readings. |
| Restart during run / connection loss | Bench | Unknown or incomplete event; no double count; reconnection recovers safely. |
| Notification delivery | Synthetic alert | Audible independent alarm separate; configured channels tested. |
| Node and server unavailable | Safely isolate monitoring only | OEM system remains independent; coverage loss detected when possible. |
| Battery voltage changes | Fixture / OEM data | Correct contextual status, no capacity claim. |
| Backups have never run | Fixture and real observation | Display unverified, not failed and not verified. |

All real testing remains observational: no flooding, forced motor exercise, switching pump power, disabling primary, float manipulations or induced wet/dry cycles. Manufacturer-approved independent alarm self-test may be performed without water addition where documented.

## Milestone reporting

Each increment: goals, implemented changes, tests/run results, remaining hardware validation, safety impact and next work package. Separate automated acceptance from physical evidence. Use a short release checklist and change log; retain reproducible fixtures. Next: finish private hardware inventory, then choose compatible hardware; firmware and analytics development can progress independently using simulated data.

## Implementation snapshot

| Work package | Status | Evidence |
|---|---|---|
| SG00 | In progress | Generic discovery checklist; installation-specific hardware compatibility pending. |
| SG01 | Foundation implemented | Docs, initial CI, ADR baseline, Python package and tests. Hosted CI pending initial push. |
| SG02a | Simulator seed implemented | Deterministic JSONL sample scenarios and automated contract tests; no physical hardware. |
| SG02b–SG09 | Planned | Firmware, sensor selection, physical acceptance, analytics and deployment. |
