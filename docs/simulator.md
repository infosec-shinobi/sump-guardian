# SG02a — Synthetic telemetry seed

The simulator generates deterministic, hypothetical observations independent of physical hardware. It is a data generator, not a hydraulic model, calibration method, evidence classifier, pump controller or certified safety test.

Run from the repository root with Python 3.13+:

```bash
PYTHONPATH=src python3 -m sump_guardian.simulator --scenario normal
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

The CLI emits 61 JSONL samples at one-second intervals, including schema version, explicitly synthetic provenance, scenario, synthetic pit identifier, elapsed time, depth in meters, primary/backup motor indication and simulated AC availability. Null represents unknown measurement, not zero. No real time, network access, devices, water, controls or external dependency are used.

| Scenario | Intended future rule context |
|---|---|
| normal | A single observed cycle lowers depth. |
| heavy_rain | More frequent short cycles. |
| float_failure | Rising water without activation. |
| blocked_discharge | Activation but water keeps rising. This is an anomaly, not a diagnosis. |
| check_valve_refill | Fast refill and repetitive cycling; not proof of a particular fault. |
| power_outage | AC absent and backup runs naturally in hypothetical trace. |
| sensor_failure | Unknown depth during motor activity. |
| overlapping_pumps | Both pumps operate; attribution must remain inconclusive independently. |

No production event importer exists yet. When implemented, it must enforce a separate synthetic namespace and never let generated events update live verification timestamps or health alerts. Values are hypothetical and must not be reused as installation thresholds.
