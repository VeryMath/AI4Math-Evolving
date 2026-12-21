import json
from pathlib import Path
import sys

import networkx as nx

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "counterexample-search/scripts"))
from search import family, verify


def leaf(g):
    return min(dict(g.degree()).values()) == 1


def cut(g):
    return next(nx.articulation_points(g), None) is not None


def compare(graphs, baseline, candidate):
    result = {"units": 0, "gains": [], "regressions": [], "invalid_certificates": [],
              "unresolved": [], "baseline_hits": 0, "candidate_hits": 0}
    for g in graphs:
        expected = verify(g)
        old, new = baseline(g), candidate(g)
        key = nx.to_graph6_bytes(g, header=False).decode("ascii").strip()
        result["units"] += 1
        if new and not expected:
            result["invalid_certificates"].append(key)
        if old == expected and new != expected:
            result["regressions"].append(key)
        if old != expected and new == expected:
            result["gains"].append(key)
        if expected and not new:
            result["unresolved"].append(key)
        result["baseline_hits"] += int(expected and old)
        result["candidate_hits"] += int(expected and new)
    if not result["units"]:
        raise ValueError("Empty evaluation")
    return result


def propose():
    for g in family(3, 5):
        if not leaf(g) and verify(g) and cut(g):
            return dict(order=len(g), edges=list(g.edges()), change="Check cut vertices after the leaf test")
    raise ValueError("No development witness for this revision")


if __name__ == "__main__":
    proposal = propose()
    result = compare(family(6, 6), leaf, lambda g: leaf(g) or cut(g))
    eligible = bool(result["gains"]) and not result["invalid_certificates"] and not result["regressions"]
    print(json.dumps(dict(proposal=proposal, held_out=result, eligible_for_review=eligible)))
    if not eligible:
        raise SystemExit(1)
