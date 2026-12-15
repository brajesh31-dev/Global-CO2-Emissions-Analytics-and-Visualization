# Development guide

## Environment
Use Python 3.11 in an isolated virtual environment and install requirements.txt. Run all commands from the repository root. Keep authorized local input files in data/raw, which is ignored by Git.

## Analytical contract
Functions in src/analytics.py accept validated tidy observations. A year is an integer from 1990 to 2019. The value column is a per-capita measure, not an absolute emissions count. Never fill unavailable values with zero. A change in aggregation requires updated tests, methodology and README.

## Frontend development
Serve website/ with Python's HTTP server. The static demo has no external runtime dependencies and uses deterministic fictional data. Keep that distinction explicit in new features. Use native semantic elements, textContent for displayed values and keyboard-accessible controls. Keep links and assets relative for future Pages subpath deployment.

## Test commands
- python -m pytest -q
- python -m compileall -q src tests
- node --check website/app.js
- python -m pip install playwright==1.55.0
- python -m playwright install chromium
- python tests/browser_check.py

Use Ubuntu 24.04 for the pinned Playwright environment. Do not treat a passed syntax check as functional browser verification.

## Changes and review
Keep commits focused, preserve historical commits and review dependency updates for compatibility. Update user-facing documentation when behavior changes. Do not introduce the supplied notebook, data, or derived exports without documented redistribution permission.


## Dependency update decisions

The test fixtures and notebook use fictional records. A green test on them
confirms supported behavior in the demo and review harness, not parity with
an uncleared source dataset. Keep the supported pandas 2.x range for
routine maintenance. Before raising the minimum to pandas 3.x, compare
missing-value handling, country codes, output dtypes and notebook tables
with an approved representative fixture. Use a separate, reviewed change
if the major upgrade is required.
