"""Simple mutation testing harness (works on Windows, no extra tools needed). Owner: Member 1.

For each mutant: copy the backend to a temp folder, change one operator, run the
regular test suite against the mutated copy. If any test fails, the mutant is KILLED.
Defect tests and UI tests are excluded, because they are expected to fail anyway.
"""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
BACKEND = HERE.parent / "app_under_test" / "backend"

# (id, operator type, file, original code, mutated code)
MUTANTS = [
    ("M1", "ROR - relational", "app/routes.py", "severity > 20", "severity > 21"),
    ("M2", "ROR - relational", "app/routes.py", "severity < 0", "severity < -1"),
    ("M3", "LOR - logical", "app/routes.py", "if not from_node or not to_node:", "if not from_node and not to_node:"),
    ("M4", "AOR - arithmetic", "app/services/graph_service.py",
     "return self.base_weight + self.congestion_value", "return self.base_weight - self.congestion_value"),
    ("M5", "ROR - relational", "app/services/graph_service.py",
     "if new_distance < distances[neighbor]:", "if new_distance > distances[neighbor]:"),
    ("M6", "SVR - value", "app/services/graph_service.py",
     "edge.congestion_value = float(severity)", "edge.congestion_value = float(severity) + 1"),
    ("M7", "CRP - constant", "app/routes.py",
     'return jsonify({"error": "edge not found"}), 404', 'return jsonify({"error": "edge not found"}), 400'),
    ("M8", "SDL - statement deletion", "app/services/graph_service.py",
     "            if current_node == destination:\n                break\n", ""),
    ("M9", "CRP - constant", "app/services/graph_service.py",
     'round(distances[destination], 3)', 'round(distances[destination], 0)'),
    ("M10", "SDL - condition removed", "app/services/graph_service.py",
     "if edge.from_node == to_node and edge.to_node == from_node:", "if False:"),
]


def run_mutant(mutant_id, kind, rel_file, original, mutated):
    with tempfile.TemporaryDirectory() as tmp:
        copy = Path(tmp) / "backend"
        shutil.copytree(BACKEND, copy, ignore=shutil.ignore_patterns("__pycache__"))
        target = copy / rel_file
        source = target.read_text(encoding="utf-8")
        if original not in source:
            return "NOT APPLIED"
        target.write_text(source.replace(original, mutated, 1), encoding="utf-8")
        env = dict(os.environ, APP_UNDER_TEST_BACKEND=str(copy))
        result = subprocess.run(
            [sys.executable, "-m", "pytest", "-q", "-x", "-p", "no:cacheprovider",
             "-m", "not defect and not ui"],
            cwd=HERE, env=env, capture_output=True, text=True)
        return "KILLED" if result.returncode != 0 else "SURVIVED"


def main():
    print(f"{'ID':<5}{'Operator':<26}{'File':<32}Result")
    print("-" * 75)
    killed = 0
    for mutant in MUTANTS:
        status = run_mutant(*mutant)
        killed += status == "KILLED"
        print(f"{mutant[0]:<5}{mutant[1]:<26}{mutant[2]:<32}{status}")
    score = killed / len(MUTANTS) * 100
    print("-" * 75)
    print(f"Mutation score = {killed}/{len(MUTANTS)} = {score:.2f}%")


if __name__ == "__main__":
    main()
