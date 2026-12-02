# Block 05 — Testing & Quality Assurance Evidence

See `docs/BLOCK_05_TEST_REPORT.md` for the full scenario-by-scenario matrix and failure-handling coverage.

**Automated command:**

```powershell
python -m pytest -v
```

**Repeatable PowerShell runner:**

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\run_block05_qa.ps1
```

The script stores local verbose output in `output\block05_pytest_results.txt` (the output directory is Git-ignored).

All provider calls in the automated suite are mocked. No real Anthropic API credits are consumed by Block 05 pytest execution.


## Recorded development result

```text
67 passed
```

The final QA run completed with zero failures. The report distinguishes deterministic mocked-provider QA from the five real Anthropic-backed tests already completed and recorded for Block 03.
