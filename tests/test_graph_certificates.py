import json
from pathlib import Path
import subprocess
import sys
import unittest

import networkx as nx


SKILLS = Path(__file__).resolve().parents[1] / "skills"


def execute(script, *args):
    process = subprocess.run([sys.executable, "-B", SKILLS / script, *args],
                             capture_output=True, text=True, check=True, timeout=60)
    return json.loads(process.stdout)


class GraphCertificates(unittest.TestCase):
    def test_witness(self):
        path = "counterexample-search/scripts/search.py"
        self.assertEqual(execute(path, "--max-order", "3")["status"], "no_cut_witness_in_range")
        result = execute(path, "--max-order", "4")
        g = nx.Graph()
        g.add_edges_from(result["edges"])
        self.assertTrue(nx.is_connected(g))
        self.assertEqual((len(g), g.number_of_edges()), (4, 4))
        g.remove_node(result["cut"])
        self.assertFalse(nx.is_connected(g))

    def test_evolution(self):
        report = execute("skill-evolution/scripts/evolve.py")
        self.assertTrue(report["eligible_for_review"])
        test = report["held_out"]
        self.assertEqual((test["units"],test["baseline_hits"],test["candidate_hits"]), (106,45,50))
        self.assertFalse(test["regressions"] or test["invalid_certificates"])
        self.assertEqual(len(test["unresolved"]), 8)
        for key in test["gains"]:
            g = nx.from_graph6_bytes(key.encode())
            self.assertEqual(len(g), 6)
            self.assertGreaterEqual(min(dict(g.degree()).values()), 2)
            self.assertTrue(list(nx.articulation_points(g)))
