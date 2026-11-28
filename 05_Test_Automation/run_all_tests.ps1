# Runs the complete test suite on Windows (PowerShell). Owner: Member 1
# Usage (from the 05_Test_Automation folder):  .\run_all_tests.ps1
Write-Host "=== 1. API, black-box and white-box tests ===" -ForegroundColor Cyan
python -m pytest -m "not ui" --junitxml=results_api.xml

Write-Host "`n=== 2. Selenium UI tests (needs Chrome + internet) ===" -ForegroundColor Cyan
python -m pytest -m ui --junitxml=results_ui.xml

Write-Host "`n=== 3. Mutation testing ===" -ForegroundColor Cyan
python mutation_testing.py
