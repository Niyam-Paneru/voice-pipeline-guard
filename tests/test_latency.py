import unittest

from audio_guard import LatencyGate, Verdict


class LatencyTests(unittest.TestCase):
    def test_empty_gate_is_incomplete(self):
        self.assertEqual(LatencyGate().verdict, Verdict.INCOMPLETE)

    def test_unfinished_stage_is_incomplete(self):
        gate = LatencyGate()
        gate.record("transcribe", 1000, 0)
        self.assertEqual(gate.verdict, Verdict.INCOMPLETE)

    def test_over_budget_suppresses_display(self):
        gate = LatencyGate()
        gate.record("transcribe", 1000, 0, 1200)
        self.assertEqual(gate.verdict, Verdict.EXCEEDED_BUDGET)
        self.assertFalse(gate.displayable)

    def test_all_stages_within_budget_display(self):
        gate = LatencyGate()
        gate.record("transcribe", 1500, 0, 1200)
        gate.record("retrieve", 500, 1200, 1400)
        self.assertTrue(gate.displayable)

    def test_unfinished_stage_report_does_not_claim_a_pass(self):
        gate = LatencyGate()
        gate.record("transcribe", 1000, 0)
        self.assertEqual(gate.report(), [("transcribe", None, 1000, False)])

    def test_reversed_timestamps_are_incomplete_in_verdict_and_report(self):
        gate = LatencyGate()
        gate.record("transcribe", 1000, 100, 50)
        self.assertEqual(gate.verdict, Verdict.INCOMPLETE)
        self.assertEqual(gate.report(), [("transcribe", None, 1000, False)])

    def test_fractional_overrun_is_not_rounded_into_a_pass(self):
        gate = LatencyGate()
        gate.record("transcribe", 1000, 0, 1000.4)
        self.assertEqual(gate.verdict, Verdict.EXCEEDED_BUDGET)
        self.assertFalse(gate.displayable)
        self.assertEqual(gate.report(), [("transcribe", 1000.4, 1000, False)])

    def test_exact_budget_boundary_is_allowed(self):
        gate = LatencyGate()
        gate.record("transcribe", 1000, 0, 1000)
        self.assertTrue(gate.displayable)
        self.assertEqual(gate.report(), [("transcribe", 1000, 1000, True)])

    def test_nonfinite_timing_fails_closed(self):
        for start, end in [
            (float("nan"), 100),
            (0, float("nan")),
            (float("inf"), float("inf")),
            (0, float("inf")),
            (float("-inf"), 0),
            (-1e308, 1e308),
        ]:
            with self.subTest(start=start, end=end):
                gate = LatencyGate()
                gate.record("transcribe", 1000, start, end)
                self.assertEqual(gate.verdict, Verdict.INCOMPLETE)
                self.assertFalse(gate.report()[0][3])

    def test_invalid_budget_fails_closed(self):
        for budget in [-1, float("nan"), float("inf"), float("-inf")]:
            with self.subTest(budget=budget):
                gate = LatencyGate()
                gate.record("transcribe", budget, 0, 100)
                self.assertEqual(gate.verdict, Verdict.INCOMPLETE)
                self.assertFalse(gate.displayable)
                self.assertFalse(gate.report()[0][3])

    def test_malformed_or_unrepresentable_data_is_incomplete(self):
        for bad in ("100", True, False, 10**1000, None, []):
            for position in range(3):
                with self.subTest(position=position, value=bad):
                    values = [100, 0, 50]
                    values[position] = bad
                    gate = LatencyGate()
                    gate.record("stage", *values)
                    self.assertEqual(gate.verdict, Verdict.INCOMPLETE)
                    self.assertFalse(gate.displayable)
                    self.assertFalse(gate.report()[0][3])


if __name__ == "__main__":
    unittest.main()
