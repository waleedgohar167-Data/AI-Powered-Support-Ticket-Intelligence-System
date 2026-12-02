$ErrorActionPreference = "Stop"

$projectRoot = (Get-Location).Path
$outputDirectory = Join-Path $projectRoot "output"
New-Item -ItemType Directory -Path $outputDirectory -Force | Out-Null
$reportPath = Join-Path $outputDirectory "final_verification.txt"

Start-Transcript -Path $reportPath -Force | Out-Null
try {
    Write-Host "=== Final project verification ===" -ForegroundColor Cyan
    Write-Host "Project root: $projectRoot"

    $requiredFiles = @(
        "README.md",
        ".env.example",
        ".gitignore",
        "requirements.txt",
        "app\main.py",
        "app\static\index.html",
        "app\static\dashboard.css",
        "app\static\dashboard.js",
        "docs\TECHNICAL_BLUEPRINT.md",
        "docs\API_SPECIFICATION.md",
        "docs\database_schema.sql",
        "docs\BLOCK_05_TEST_REPORT.md",
        "docs\BLOCK_06_FINALIZATION.md",
        "docs\BLOCK_07_FINAL_SUBMISSION.md",
        "docs\DEMO_GUIDE.md",
        "docs\FINAL_SUBMISSION_CHECKLIST.md"
    )

    $missing = @($requiredFiles | Where-Object { -not (Test-Path (Join-Path $projectRoot $_)) })
    if ($missing.Count -gt 0) {
        Write-Host "Missing required files:" -ForegroundColor Red
        $missing | ForEach-Object { Write-Host " - $_" }
        throw "Final documentation/file check failed."
    }
    Write-Host "Required application and documentation files: PASS" -ForegroundColor Green

    $exampleLines = Get-Content (Join-Path $projectRoot ".env.example")
    $keyLine = $exampleLines | Where-Object { $_ -match '^\s*ANTHROPIC_API_KEY\s*=' } | Select-Object -First 1
    if ($null -eq $keyLine -or $keyLine -notmatch '^\s*ANTHROPIC_API_KEY\s*=\s*$') {
        throw ".env.example must contain an empty ANTHROPIC_API_KEY placeholder. Review it locally; do not print or share a real key."
    }
    Write-Host ".env.example key placeholder is empty: PASS" -ForegroundColor Green

    if (Test-Path (Join-Path $projectRoot ".env")) {
        git check-ignore -q .env
        if ($LASTEXITCODE -ne 0) {
            throw ".env exists but Git does not ignore it. Stop and fix .gitignore before staging."
        }
        $trackedEnv = git ls-files -- .env
        if ($trackedEnv) {
            throw ".env is tracked by Git. Do not push until it is removed from tracking and any exposed key has been rotated."
        }
        Write-Host ".env exists, is ignored, and is not tracked: PASS" -ForegroundColor Green
    } else {
        Write-Host ".env not present in this working copy; .env.example is available." -ForegroundColor Yellow
    }

    # Scan source/documentation text for a typical Anthropic secret prefix without printing matches.
    $excluded = @(".git", ".venv", "venv", "output", "__pycache__", ".pytest_cache")
    $textExtensions = @(".py", ".md", ".ps1", ".html", ".js", ".css", ".sql", ".txt", ".example")
    $scanFiles = Get-ChildItem -Path $projectRoot -Recurse -File | Where-Object {
        $relative = $_.FullName.Substring($projectRoot.Length).TrimStart('\', '/')
        $parts = $relative -split '[\\/]'
        ($parts | Where-Object { $excluded -contains $_ }).Count -eq 0 -and
        $textExtensions -contains $_.Extension.ToLowerInvariant() -and
        $_.Name -ne ".env"
    }
    $secretMatch = $false
    foreach ($file in $scanFiles) {
        if (Select-String -LiteralPath $file.FullName -Pattern 'sk-ant-[A-Za-z0-9_-]{20,}' -Quiet -ErrorAction SilentlyContinue) {
            $secretMatch = $true
            break
        }
    }
    if ($secretMatch) {
        throw "A potential Anthropic secret pattern was found in a project text file. The matching content was not displayed. Review locally and rotate any exposed key."
    }
    Write-Host "Source/documentation secret-prefix scan: PASS (no matching pattern found)" -ForegroundColor Green

    Write-Host "=== Running complete automated test suite ===" -ForegroundColor Cyan
    python -m pytest -v
    $pytestExitCode = $LASTEXITCODE
    if ($pytestExitCode -ne 0) {
        throw "pytest failed with exit code $pytestExitCode."
    }
    Write-Host "Automated tests: PASS" -ForegroundColor Green

    Write-Host "=== Git review ===" -ForegroundColor Cyan
    git diff --check
    if ($LASTEXITCODE -ne 0) {
        throw "git diff --check reported whitespace errors."
    }
    Write-Host "Working-tree whitespace check: PASS" -ForegroundColor Green
    Write-Host "Review the staged-file list before committing. Never stage .env, local database files, .venv or secrets."
    git status -sb

    Write-Host "Final verification completed successfully." -ForegroundColor Green
    Write-Host "Full report: output\final_verification.txt"
}
finally {
    Stop-Transcript | Out-Null
}
