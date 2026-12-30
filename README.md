# Sump Guardian
**Know your sump system is working.**

Project charter • v0.1 • 2026-12-29 • Proposed

Sump Guardian is a local-first, read-only sump pump observability and condition-monitoring project. It gathers evidence from naturally occurring pump cycles, detects abnormal operation and reports when evidence is stale or missing. It is an additional layer of awareness, not a replacement for the sump pump, its controls, backup power or a standalone alarm.

## Project objectives

- Monitor one or more residential sump pits with primary and optional battery-backed pumps.
- Detect high water, unexpected backup activity, pump inactivity during elevated water, excessive runtime, short cycling and loss of monitoring.
- Correlate motor activity with changing water depth to assess observed functional performance.
- Report the time and outcome of the most recent successful observed cycle for each pump separately.
- Collect data locally; support existing Prometheus and Grafana deployments, including container hosts.
- Make the design reproducible, documented and adaptable to other installations.

## Non-negotiable safety boundary

Sump Guardian never starts, stops, switches, bypasses or otherwise controls a pump. It never adds water to a pit and never intentionally causes a dry run, raises a float or disables a primary pump to provoke backup activation. This exclusion applies to all roadmap phases, firmware, remote APIs and automation. No relay or controllable outlet in the pump power path. No modifications to original pump cords, controllers or protection devices. Only observe naturally occurring operation.

Normal pump operation and independent local high-water alarming must remain functional if every Sump Guardian component fails, loses power or is removed. Follow the actual equipment documentation; mains work, if needed for a monitoring installation, belongs with a qualified electrician.

## What success means

| Capability | Success criterion |
|---|---|
| Dependability | Monitoring cannot interfere with either primary or backup pump's normal operation. |
| Evidence | A verified natural cycle requires reliable motor-state and level-change evidence. |
| Visibility | Every pump has a last-observed cycle, last verified cycle, and evidence status; never imply an untested backup is healthy. |
| Availability | Independent local alarm remains available when the monitoring stack is down. |
| Security | No cloud dependency, no public-facing devices, no pump-actuation API. |
| Maintainability | Reproducible deployment, calibration instructions, documented thresholds and tests. |

## Proposed system

- One low-voltage monitoring node per pit.
- Dedicated high-water alarm independent of the DIY node.
- Read-only sensing for AC pump, DC pump, water level, battery/charger and local environment.
- Local network to Prometheus, Grafana and Alertmanager (or existing Grafana alerting).
- Notifications to the homeowner; no automatic corrective action on plumbing equipment.

## Project documents

- [Architecture](docs/architecture.md) — technical architecture, interfaces, safety and evidence model.
- [Roadmap](ROADMAP.md) — incremental implementation, acceptance gates, initial hardware discovery.
- [Branding](docs/branding.md) — identity and dashboard design direction.

## Current phase

Repository foundation and a deterministic simulator are available. No firmware or hardware deployment is yet validated. Pilot one pit before replicating. Confirm pump/controller models, pit geometry, alarm arrangement and sensor feasibility first. Licensing and project name clearance remain undecided; public visibility alone does not grant an open-source license.

## Quick start (synthetic data only)

Requires Python 3.13 or newer. No third-party runtime packages or hardware access.

```sh
PYTHONPATH=src python3 -m sump_guardian.simulator --scenario normal
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

See [simulator contract](docs/simulator.md), [validation backlog](docs/validation-todo.md) and [development handoff](docs/development-handoff.md). Keep household photographs, equipment serial numbers and private deployment configs out of this public repository.
