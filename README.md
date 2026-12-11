# Global CO₂ Emissions Analytics and Visualization

**Carbon Atlas — a reproducible environmental analytics toolkit and interactive visualization laboratory.**

![Python](https://img.shields.io/badge/Python-3.11-3776AB)
![License](https://img.shields.io/badge/License-MIT-green)
![CI](https://github.com/brajesh31-dev/Global-CO2-Emissions-Analytics-and-Visualization/actions/workflows/ci.yml/badge.svg)

Maintained by [Brajesh Kumar](https://github.com/brajesh31-dev) · [Portfolio](https://brajesh31.com)

## Contents

- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Data contract](#data-contract)
- [Installation](#installation)
- [Python analysis](#python-analysis)
- [Interactive demonstration](#interactive-demonstration)
- [Statistical interpretation](#statistical-interpretation)
- [Repository structure](#repository-structure)
- [Testing and quality](#testing-and-quality)
- [Documentation](#documentation)
- [Development status](#development-status)
- [License](#license)

## Overview

Annual per-capita emissions data can help describe differences across reporting economies and changes over time. However, inconsistent coverage, missing observations and incorrect aggregation can make visualizations misleading. Carbon Atlas separates schema validation, descriptive statistics and visualization so that the interpretation of each measure is explicit.

The software targets a historical annual data schema spanning 1990–2019. It does not bundle the supplied original notebook or CSV while their redistribution terms remain unverified. The web demonstration uses fictional records exclusively; its charts are illustrations, not measurements.

## Features

| Research pipeline | Browser demonstration |
| --- | --- |
| Annual and regional means and medians | Year and region controls |
| Country-code and indicator validation | Searchable fictional economy table |
| Duplicate year handling | Coverage indicators |
| Missing data preservation | Historical trend with equivalent HTML table |
| Selected-year rankings | Two-economy comparison |
| Heatmap-ready matrix | Local fictional CSV export |
| Adjacent-year changes | Responsive layout and keyboard controls |

## Architecture

```mermaid
flowchart LR
  A[Authorized local CSV] --> B[Schema validation]
  B --> C[Tidy observations]
  C --> D[Statistics and rankings]
  C --> E[Heatmap and changes]
  F[Fictional records] --> G[Client-side filtering]
  G --> H[Chart and table]
  G --> I[CSV export]
```

The Python layer and browser layer are intentionally independent. The browser does not transmit data or load the supplied dataset. Python analysis runs locally; GitHub Pages cannot execute a Python kernel.

## Data contract

| Field | Interpretation |
| --- | --- |
| Country Name | Economy display name |
| country_code | Unique economy identifier |
| Region | Supplied regional category |
| Indicator Name | CO2 emissions (metric tons per capita) |
| 1990–2019 | Annual numeric values, possibly missing |

An identical duplicate 2019 column is tolerated, but conflicting duplicates are rejected. Numeric observations must be finite and nonnegative. Missing observations are not converted to zero. The raw dataset is excluded from version control. Consult [dataset setup](data/README.md) for the expected format.

## Installation

Python 3.11 is the CI target. From a local clone:

```bash
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows PowerShell alternative: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest -q
```

## Python analysis

Provide your authorized compatible CSV locally, then run:

```python
from src.analytics import load_data, coverage, trend, rankings, heatmap, changes

data = load_data("data/raw/CO2_emission.csv")
print(coverage(data))
print(trend(data).tail())
print(trend(data, regional=True).tail())
print(rankings(data, 2019, limit=20))
matrix = heatmap(data)
annual_changes = changes(data)
```

The returned tidy data preserves one row per economy-year, including missing values. Coverage counts reflect reporting observations rather than imputations.

## Local research notebook

Open [the independently developed notebook](notebooks/carbon_atlas_local_analysis.ipynb) with Jupyter after supplying a compatible authorized local CSV. It reproduces six analytical views using the repository API without embedding the dataset or stored outputs. Set CARBON_ATLAS_CSV to override the local path. The notebook smoke test executes on fictional inputs; review its CI result before release.

## Interactive demonstration

```bash
python -m http.server 8000 --directory website
```

Open http://localhost:8000. Select a year and region, search fictional economy names, inspect the trend and comparison, and export the selected fictional records. No external API or account is required. The project is not yet deployed.

## Statistical interpretation

The arithmetic mean is an unweighted mean across reporting economies. It is not a population-weighted global per-capita measure or absolute global emissions. A changing reporting panel can influence the mean; changes in the chart do not establish causation. Relative year-over-year change requires a positive previous value and adjacent observations. Rankings omit missing values in the Python pipeline. See [methodology](docs/METHODOLOGY.md).

## Repository structure

```text
.github/             CI and dependency update configuration
data/                Local input instructions
docs/                Methodology, architecture, testing and licensing
src/analytics.py     Reusable analytical functions
tests/               Fictional regression fixtures
website/             Static interactive demonstration
LICENSE              MIT software license
README.md            Project guide
requirements.txt     Python dependencies
```

## Testing and quality

GitHub Actions runs Python regression tests, Python compilation checks and JavaScript syntax validation. Additional workflows attempt Chromium desktop/mobile regression checks and dependency auditing. Their outcomes must be checked independently. Tests use fictional fixtures without requiring the original data. The CI badge reports workflow status; it does not certify scientific validity, accessibility or deployment.

Before release, verify browser behavior at mobile and desktop sizes, review dependency alerts, confirm data provenance, inspect archive contents and verify the exact tagged commit. See [testing](docs/TESTING.md) and [accessibility](ACCESSIBILITY.md).

## Documentation

| Document | Purpose |
| --- | --- |
| [Architecture](docs/ARCHITECTURE.md) | Research and browser layers |
| [Methodology](docs/METHODOLOGY.md) | Units, aggregation and limitations |
| [Testing](docs/TESTING.md) | Regression and release checks |
| [Development](docs/DEVELOPMENT.md) | Local environment and engineering workflow |
| [Deployment](docs/DEPLOYMENT.md) | GitHub Pages and publication checks |
| [Python API reference](docs/API-REFERENCE.md) | Analytical functions and contracts |
| [Licensing](docs/LICENSING.md) | Software and data boundaries |
| [Data setup](data/README.md) | Local authorized input |
| [Web preview](website/README.md) | Browser demonstration |
| [Contributing](CONTRIBUTING.md) | Development guidelines |
| [Security](SECURITY.md) | Private vulnerability reporting |
| [Support](SUPPORT.md) | Troubleshooting and issue reports |
| [Accessibility](ACCESSIBILITY.md) | Inclusive design verification |
| [Roadmap](ROADMAP.md) | Pending milestones |
| [Changelog](CHANGELOG.md) | Unreleased changes |
| [Release gates](docs/RELEASE-BLOCKERS.md) | Required publication checks |
| [Draft release notes](RELEASE_NOTES.md) | Candidate scope and verified baseline |

## Development status

This is an unreleased analytical implementation. A new local-input notebook is available; its fictional-input smoke test passed on commit 642cee37a695561404d83bc0b4afdd4f028a369b. The original notebook's redistribution permissions remain pending. Verified geographic visualization, final browser testing and GitHub Pages publication are pending. The original source notebook, raw dataset and derived exports remain outside the public repository until their permissions are confirmed.

## License

New repository software and documentation are covered by the [MIT License](LICENSE), copyright 2026 Brajesh Kumar, to the extent of the copyright holder's rights. This does not license external data or the separately supplied original notebook. Third-party dependencies retain their own terms. See [licensing scope](docs/LICENSING.md).
