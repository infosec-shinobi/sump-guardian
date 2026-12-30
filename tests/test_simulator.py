import contextlib
import io
import json
import unittest

from sump_guardian.simulator import SCENARIOS, generate, main


class SimulatorTests(unittest.TestCase):
    def test_every_scenario_is_deterministic_marked_and_ordered(self):
        for name in SCENARIOS:
            with self.subTest(name=name):
                samples = list(generate(name))
                self.assertEqual(samples, list(generate(name)))
                self.assertEqual([s.elapsed_seconds for s in samples], list(range(61)))
                self.assertTrue(all(s.source == "synthetic" and s.scenario == name
                                    and s.schema_version == 1 for s in samples))
                self.assertTrue(all(s.level_meters is None or s.level_meters >= 0
                                    for s in samples))

    def test_normal_cycle_reduces_level(self):
        s = list(generate("normal"))
        self.assertFalse(s[19].primary_running)
        self.assertTrue(s[20].primary_running)
        self.assertFalse(s[30].primary_running)
        self.assertGreater(s[20].level_meters, s[30].level_meters)

    def test_heavy_rain_and_refill_are_distinct(self):
        def starts(name):
            states = [s.primary_running for s in generate(name)]
            return sum(not a and b for a, b in zip(states, states[1:]))
        self.assertGreater(starts("check_valve_refill"), starts("heavy_rain"))
        self.assertGreater(starts("heavy_rain"), starts("normal"))

    def test_failed_float_with_rising_level(self):
        s = list(generate("float_failure"))
        self.assertFalse(any(x.primary_running for x in s))
        self.assertGreater(s[-1].level_meters, s[0].level_meters)

    def test_blocked_discharge_while_running(self):
        s = list(generate("blocked_discharge"))
        self.assertTrue(s[-1].primary_running)
        self.assertGreater(s[-1].level_meters, s[20].level_meters)

    def test_power_loss_and_backup(self):
        s = list(generate("power_outage"))
        self.assertTrue(s[14].ac_available)
        self.assertFalse(s[15].ac_available)
        self.assertTrue(s[35].backup_running)
        self.assertFalse(any(x.primary_running for x in s))
        self.assertGreater(s[35].level_meters, s[45].level_meters)

    def test_level_sensor_failure_is_null_not_zero(self):
        s = list(generate("sensor_failure"))
        self.assertIsNotNone(s[19].level_meters)
        self.assertTrue(s[20].primary_running)
        self.assertTrue(all(x.level_meters is None for x in s[20:]))

    def test_overlap_fixture(self):
        s = list(generate("overlapping_pumps"))
        self.assertTrue(s[25].primary_running and s[25].backup_running)

    def test_invalid_scenario(self):
        with self.assertRaises(ValueError):
            list(generate("unknown"))

    def test_cli_emits_jsonl_with_provenance(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(main(["--scenario", "normal"]), 0)
        lines = [json.loads(line) for line in output.getvalue().splitlines()]
        self.assertEqual(len(lines), 61)
        self.assertTrue(all(line["source"] == "synthetic" for line in lines))


if __name__ == "__main__":
    unittest.main()
