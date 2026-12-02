$ErrorActionPreference = "Stop"

$projectRoot = (Get-Location).Path
$outputDirectory = Join-Path $projectRoot "output"
New-Item -ItemType Directory -Path $outputDirectory -Force | Out-Null
$reportPath = Join-Path $outputDirectory "block05_pytest_results.txt"

Write-Host "Running complete Block 05 QA and regression suite..." -ForegroundColor Cyan
python -m pytest -v 2>&1 | Tee-Object -FilePath $reportPath
$pytestExitCode = $LASTEXITCODE

if ($pytestExitCode -ne 0) {
    Write-Error "QA suite failed. Review $reportPath and resolve failures before submission."
    exit $pytestExitCode
}

Write-Host "QA suite passed. Output saved to output\block05_pytest_results.txt" -ForegroundColor Green
