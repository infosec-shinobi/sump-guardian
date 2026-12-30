"""Deterministic synthetic samples, not live telemetry or pump control."""
from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass
from collections.abc import Iterator, Sequence

SCHEMA_VERSION = 1
SCENARIOS = (
    "normal",
    "heavy_rain",
    "float_failure",
    "blocked_discharge",
    "check_valve_refill",
    "power_outage",
    "sensor_failure",
    "overlapping_pumps",
)


@dataclass(frozen=True, slots=True)
class Sample:
    schema_version: int
    source: str
    scenario: str
    pit: str
    elapsed_seconds: int
    level_meters: float | None
    primary_running: bool | None
    backup_running: bool | None
    ac_available: bool | None


def generate(scenario: str) -> Iterator[Sample]:
    """Emit 61 deterministic 1-second observations for a hypothetical pit."""
    if scenario not in SCENARIOS:
        raise ValueError(f"unknown scenario: {scenario}")
    for t in range(61):
        primary = backup = False
        ac = True
        # All levels and times are illustrative, not configured real thresholds.
        level = 0.10 + 0.004 * t
        if scenario == "normal":
            primary = 20 <= t < 30
            if t >= 20:
                level = 0.18 - 0.008 * min(t - 20, 10) + 0.001 * max(t - 30, 0)
        elif scenario == "heavy_rain":
            pos = t % 20
            primary = 10 <= pos < 20
            level = 0.10 + 0.008 * (pos if pos <= 10 else 20 - pos)
        elif scenario == "float_failure":
            level = 0.10 + 0.006 * t
        elif scenario == "blocked_discharge":
            primary = t >= 20
            level = 0.10 + 0.004 * t
        elif scenario == "check_valve_refill":
            pos = t % 10
            primary = 5 <= pos < 10
            level = 0.10 + 0.016 * (pos if pos <= 5 else 10 - pos)
        elif scenario == "power_outage":
            ac = t < 15
            backup = 35 <= t < 45
            if t >= 35:
                level = 0.24 - 0.012 * min(t - 35, 10) + 0.001 * max(t - 45, 0)
        elif scenario == "sensor_failure":
            primary = 20 <= t < 30
            if t >= 20:
                level = None
        elif scenario == "overlapping_pumps":
            primary = 20 <= t < 40
            backup = 25 <= t < 35
            if t >= 20:
                level = 0.18 - 0.004 * min(t - 20, 20) + 0.001 * max(t - 40, 0)
        yield Sample(
            SCHEMA_VERSION, "synthetic", scenario, "sim-pit-01", t,
            None if level is None else round(level, 4), primary, backup, ac,
        )


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scenario", required=True, choices=SCENARIOS)
    args = parser.parse_args(argv)
    for sample in generate(args.scenario):
        print(json.dumps(asdict(sample), allow_nan=False, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
