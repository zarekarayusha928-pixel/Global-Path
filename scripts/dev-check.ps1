# GlobalPath — Run baseline lint, typecheck, test, and build checks.
# Usage (from repository root): .\scripts\dev-check.ps1

$ErrorActionPreference = "Stop"

Write-Host "== Backend checks ==" -ForegroundColor Cyan
Push-Location backend
if (Test-Path ".\.venv\Scripts\python.exe") {
    .\.venv\Scripts\python.exe -m ruff check .
    .\.venv\Scripts\python.exe -m pytest
} else {
    Write-Warning "backend\.venv not found. Create it first per backend\README.md."
}
Pop-Location

Write-Host "== Frontend checks ==" -ForegroundColor Cyan
Push-Location frontend
npm run typecheck
npm test
npm run build
Pop-Location

Write-Host "All checks finished." -ForegroundColor Green
