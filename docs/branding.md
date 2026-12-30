# Sump Guardian — Brand & Product Identity
**Version 0.1 | Proposed | 2026-12-29**

## Name and positioning

**Sump Guardian** (working name)
**Tagline:** Know your sump system is working.
**Descriptor:** Local-first sump pump observability and condition monitoring.

Alternative tagline: Evidence, not assumptions.

The brand should communicate calm, reliability, clarity and the ability to understand the home's protective equipment. It is an independent monitoring layer and does not promise flood prevention or guaranteed readiness. The name has not been checked for trademark or domain availability; conduct clearance before any commercial or public release.

## Brand architecture

| Name | Role |
|---|---|
| Sump Guardian | Overall project / system |
| Guardian Node | Low-voltage read-only sensing node per pit |
| Guardian Evidence | Natural-cycle validation logic and records |
| Guardian Dashboard | Grafana views, alerts and coverage |

Use simple node names (sg-node-01, sg-node-02) and user-configured pit names. Technical internal identifiers may use the sg_ prefix.

## Logo direction (concept; not final artwork)

A restrained shield outline containing a water droplet above two short horizontal water lines, with a small separated signal/pulse motif representing observation. No lock, guarantee symbol, imitation of Basement Defender artwork or implied certification seal. Use a one-color version on firmware labels and a navy/teal variant in the dashboard. Wordmark: Sump Guardian in a clean medium-weight sans-serif; use sentence case for surrounding text. A standalone compact icon for device enclosures and favicon can be developed after name approval. No logo file has been produced yet.

## Palette

| Purpose | Color | Hex |
|---|---|---|
| Primary ink / dark background | Deep Navy | #10283C |
| Primary identity | Teal | #137F82 |
| Water signal | Blue | #3B9AD6 |
| Surface | Off White | #F5F8FA |
| Dark surface | Slate | #20394C |
| Verified / normal | Green | #26834B |
| Advisory / caution | Amber | #C47B10 |
| Critical | Red | #C3383E |
| Unknown / stale | Blue Gray | #64748B |

Use accessible contrast for text; colors above are a starting palette, not verified for every light/dark pairing. Pair every health indicator with icon and explicit text. Never use green as a default value when measurements are absent.

Typography: Inter or system sans-serif for UI and reports; a monospace system font for metrics/config. Numerical values should use tabular figures. Prioritize readable labels, small-screen readability, and conspicuous critical alarms over decoration.

## Dashboard direction

Overview: four distinct pump cards (primary + backup per pit), top-level critical alerts, monitoring coverage and per-pit water level. Each card shows current observation state, last observed motor run, last verified cycle, evidence status and current quality, without implying a backup is ready based solely on voltage.

Detail: 24-hour water level and motor timeline with alert thresholds, runtime and cycle history, backup activity, battery/charger context, verification age, sensor freshness. Use Grafana's native panels and responsive layout.

Status vocabulary:
- **Normal observation** — current measured conditions within configured bounds, not guaranteed readiness.
- **Verified cycle** — qualifying historic naturally occurring evidence.
- **Unverified** — no qualifying evidence.
- **Evidence aged** — qualifying evidence is outside the review window.
- **Monitoring degraded** — a sensor or component is unavailable.
- **Attention / Critical** — active actionable anomaly / danger.

Voice: concise, plain, factual and actionable. Example:
- “Pit 1: water is above the high-water threshold. Check the sump system now.”
- “Pit 2 backup: no successful hydraulic cycle observed yet.”
- “Pit 1 node unavailable. Pump operation is unknown; independent alarm is separate.”

Avoid claims such as “flood-proof,” “guaranteed protected,” “daily test passed” or “all healthy” when coverage is incomplete.

## Next brand deliverables

After feedback: vector logo and monochrome icon, device label template, Grafana theme/dashboard JSON, README banner and screenshot kit. Decide on project name clearance and licensing before public release.
