import argparse
import json
from pathlib import Path
import sys

import networkx as nx

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "openevolve-experiment-workflow/examples"))
from mathematical_evolution import Candidate, counterexample_evaluate


def family(low, high):
    if not 3 <= low <= high <= 7:
        raise ValueError("Atlas range is 3 through 7")
    for graph in nx.graph_atlas_g():
        if low <= len(graph) <= high and graph.number_of_edges() >= len(graph) and nx.is_connected(graph):
            yield graph


def verify(graph):
    candidate = Candidate("graph", (len(graph), tuple(graph.edges())))
    report = counterexample_evaluate(candidate)
    if not report["valid"]:
        raise ValueError(report["reason"])
    return report["metrics"]["hamiltonian_cycles"] == 0


def find_witness(limit):
    count = 0
    for graph in family(3, limit):
        count += 1
        if not verify(graph):
            continue
        for vertex in nx.articulation_points(graph):
            remaining = graph.copy()
            remaining.remove_node(vertex)
            pieces = [sorted(c) for c in nx.connected_components(remaining)]
            if len(pieces) < 2:
                raise ArithmeticError("Invalid cut")
            return dict(status="refuted", tested=count, order=len(graph), edges=list(graph.edges()),
                        cut=vertex, components=pieces, spanning_cycles=0)
    return dict(status="no_cut_witness_in_range", tested=count, max_order=limit)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-order", type=int, required=True)
    print(json.dumps(find_witness(parser.parse_args().max_order)))
