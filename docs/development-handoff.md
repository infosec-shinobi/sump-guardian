# Development handoff

Source of truth: repository main branch, README, ROADMAP.md, docs/architecture.md, docs/branding.md, docs/session-log.md, docs/validation-todo.md and docs/adr/0001-design-baseline.md.

Current: SG00 hardware discovery in progress; SG01 repository foundation and SG02a synthetic seed introduced. Public repository: do not commit household inventory, photos, addresses, secrets, serial numbers or local network data. Hardware models and safe sensing methods remain unverified.

Next:
1. Gather installation details privately; review applicable OEM documentation and independent alarm options before specifying real sensors.
2. Define typed sample/event schema and evidence classifier with explicit unknown/overlap states; expand simulator fixtures for clock gaps, stale data, resets, short cycles and incomplete signal.
3. Add tests for classifier, timestamps, provenance and isolation; keep synthetic and live records separate.
4. Explore read-only ESPHome bench node when hardware selection is available. No pump outputs, controls or real-world induced tests.

Use Python 3.13 minimum (3.14 target). All current simulator dependencies are standard library; no mandatory cloud/Home Assistant. Run tests with PYTHONPATH=src python3.13 -m unittest discover -s tests -v. Update roadmap, validation backlog, session log and ADRs after each increment. Clearly separate automated from physical evidence.
