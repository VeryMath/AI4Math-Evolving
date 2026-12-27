import argparse
from fractions import Fraction
import json
from pathlib import Path


def rational(value):
    if type(value) not in (int, str):
        raise ValueError("Use integers or rational strings for exact checking")
    return Fraction(value)


def inner(left, right):
    return sum(x * y for x, y in zip(left, right, strict=True))


def matvec(matrix, vector):
    return tuple(inner(row, vector) for row in matrix)


def matrix_data(data, key):
    matrix = tuple(tuple(map(rational, row)) for row in data["matrix"])
    vector = tuple(map(rational, data[key]))
    if not matrix or len(matrix) != len(vector) or any(len(r) != len(matrix) for r in matrix):
        raise ValueError("Expected a nonempty square matrix and a full state of matching size")
    return matrix, vector


def function(data):
    coefficients = tuple(map(rational, data["coefficients"]))
    if not coefficients:
        raise ValueError("A polynomial needs at least one coefficient")
    point = rational(data["point"])
    hypotheses = {"continuous_polynomial": True, "zero_at_0": coefficients[0] == 0,
                  "zero_at_1": sum(coefficients) == 0, "in_unit_interval": 0 <= point <= 1}
    value = sum(c * point ** i for i, c in enumerate(coefficients))
    return hypotheses, value > 0, {"value": str(value), "required": "f(x) <= 0"}


def quadratic(data):
    matrix, vector = matrix_data(data, "vector")
    hypotheses = {"symmetric": matrix == tuple(zip(*matrix)),
                  "positive_diagonal": all(row[i] > 0 for i, row in enumerate(matrix))}
    value = inner(vector, matvec(matrix, vector))
    return hypotheses, value < 0, {"quadratic_form": str(value), "required": "v^T A v >= 0"}


def orbit(data):
    matrix, start = matrix_data(data, "start")
    steps = data["steps"]
    if type(steps) is not int or not 1 <= steps <= 10000:
        raise ValueError("Expected a step budget between 1 and 10000")
    orthogonal = all(inner(a, b) == int(i == j) for i, a in enumerate(matrix)
                     for j, b in enumerate(matrix))
    if not orthogonal:
        return {"orthogonal": False}, False, {}
    states = [start]
    period = None
    for t in range(1, steps + 1):
        states.append(matvec(matrix, states[-1]))
        if states[-1] == start:
            period = t
            break
    return {"orthogonal": True}, period is not None and period > 1, {
        "states": [list(map(str, state)) for state in states], "least_period": period,
        "required": "The sequence x_(k+1) = A x_k converges.",
        "checked_steps": len(states) - 1,
    }


def contains_float(value):
    if isinstance(value, dict):
        return any(contains_float(v) for v in value.values())
    if isinstance(value, list):
        return any(contains_float(v) for v in value)
    return isinstance(value, float)


def check(data):
    checks = {"function": function, "matrix": quadratic, "orbit": orbit}
    if data["kind"] not in checks:
        raise ValueError("Unknown witness family")
    if contains_float(data):
        return {"input": data, "status": "numerical_candidate", "checked": False}
    hypotheses, fails, details = checks[data["kind"]](data)
    status = "ineligible" if not all(hypotheses.values()) else (
        "exact_counterexample" if fails else "no_witness_in_checked_range")
    return {"input": data, "status": status, "checked": True,
            "hypotheses": hypotheses, "certificate": details}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verify rational function, matrix and orbit witnesses")
    parser.add_argument("file", type=Path, nargs="?",
                        default=Path(__file__).resolve().parents[1] / "examples/witnesses.json")
    args = parser.parse_args()
    examples = json.loads(args.file.read_bytes())
    if not isinstance(examples, list) or not examples:
        raise ValueError("Expected at least one candidate")
    print(json.dumps([check(x) for x in examples], ensure_ascii=False, indent=2, allow_nan=False))
