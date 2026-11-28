#!/usr/bin/env bash
# Runs the complete test suite on Linux/macOS. Owner: Member 1
cd "$(dirname "$0")"
echo "=== 1. API, black-box and white-box tests ==="
python3 -m pytest -m "not ui" --junitxml=results_api.xml
echo "=== 2. Selenium UI tests (needs Chrome + internet) ==="
python3 -m pytest -m ui --junitxml=results_ui.xml
echo "=== 3. Mutation testing ==="
python3 mutation_testing.py
