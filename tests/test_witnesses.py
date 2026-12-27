from fractions import Fraction
import json
from pathlib import Path
import subprocess
import sys
import unittest


PACKAGE = Path(__file__).resolve().parents[1] / "skills/counterexample-search"
sys.path.insert(0, str(PACKAGE / "scripts"))
from witnesses import check


class WitnessTests(unittest.TestCase):
    def test_examples_independently(self):
        result = subprocess.run([sys.executable, PACKAGE / "scripts/witnesses.py"],
                                check=True, capture_output=True)
        function, matrix, orbit = json.loads(result.stdout)
        for record in (function, matrix, orbit):
            self.assertEqual("exact_counterexample", record["status"])
            self.assertTrue(all(record["hypotheses"].values()))
        x = Fraction(function["input"]["point"])
        self.assertEqual(x * (1-x), Fraction(function["certificate"]["value"]))
        self.assertEqual(-2, int(matrix["certificate"]["quadratic_form"]))
        states = orbit["certificate"]["states"]
        self.assertEqual(4, orbit["certificate"]["least_period"])
        self.assertEqual(states[0], states[-1])
        self.assertEqual(4, len({tuple(x) for x in states[:-1]}))
        for (x, y), (u, v) in zip(states, states[1:]):
            self.assertEqual((-int(y), int(x)), (int(u), int(v)))

    def test_hypotheses_and_exactness(self):
        for record in [
            dict(kind="function", coefficients=[0, 1], point=1),
            dict(kind="matrix", matrix=[[1, 3], [0, 1]], vector=[1, -1]),
            dict(kind="orbit", matrix=[[2]], start=[1], steps=4),
        ]:
            self.assertEqual("ineligible", check(record)["status"])
        candidate = check(dict(kind="function", coefficients=[0, 1, -1], point=0.5))
        self.assertFalse(candidate["checked"])
        self.assertEqual("numerical_candidate", candidate["status"])

    def test_first_return_requires_every_coordinate(self):
        rotation = [[0, -1], [1, 0]]
        for start, steps in [([1, 1], 3), ([0, 0], 12)]:
            result = check(dict(kind="orbit", matrix=rotation, start=start, steps=steps))
            self.assertEqual("no_witness_in_checked_range", result["status"])
        with self.assertRaises(ValueError):
            check(dict(kind="orbit", matrix=rotation, start=[1], steps=8))
