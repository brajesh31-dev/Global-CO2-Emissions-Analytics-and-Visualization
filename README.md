<div align="center">

<img src="assets/banners/carbon-atlas.svg" alt="Carbon Atlas — Global CO₂ Emissions Analytics and Visualization" width="100%">

# Global CO₂ Emissions Analytics and Visualization

**Carbon Atlas · Environmental Data Science · Reproducible Analytics · Interactive Visualization**

A Python research toolkit and browser-based analytics laboratory for exploring annual carbon dioxide emissions per capita, comparing reporting economies, assessing data coverage and communicating statistical limitations.

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=for-the-badge&logo=jupyter&logoColor=white)](notebooks/carbon_atlas_local_analysis.ipynb)
[![Pandas](https://img.shields.io/badge/Pandas-Analytics-150458?style=for-the-badge&logo=pandas)](src/analytics.py)
[![JavaScript](https://img.shields.io/badge/JavaScript-Static%20Demo-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)](website/)
[![MIT](https://img.shields.io/badge/License-MIT-2EA44F?style=for-the-badge)](LICENSE)

[![Analytics CI](https://github.com/brajesh31-dev/Global-CO2-Emissions-Analytics-and-Visualization/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/brajesh31-dev/Global-CO2-Emissions-Analytics-and-Visualization/actions/workflows/ci.yml)
[![Browser verification](https://github.com/brajesh31-dev/Global-CO2-Emissions-Analytics-and-Visualization/actions/workflows/browser.yml/badge.svg?branch=main)](https://github.com/brajesh31-dev/Global-CO2-Emissions-Analytics-and-Visualization/actions/workflows/browser.yml)
[![Security audit](https://github.com/brajesh31-dev/Global-CO2-Emissions-Analytics-and-Visualization/actions/workflows/security.yml/badge.svg?branch=main)](https://github.com/brajesh31-dev/Global-CO2-Emissions-Analytics-and-Visualization/actions/workflows/security.yml)

[🌐 Live fictional dashboard](https://brajesh31-dev.github.io/Global-CO2-Emissions-Analytics-and-Visualization/) · [📊 Compare coverage](docs/METHODOLOGY.md#work-through-a-changing-coverage-example) · [Explore the research notebook](notebooks/carbon_atlas_local_analysis.ipynb) · [Preview locally](#quick-start) · [Technical documentation](#documentation-center) · [Release notes](RELEASE_NOTES.md)

Maintained by **[Brajesh Kumar](https://github.com/brajesh31-dev)** · [Portfolio](https://brajesh31.com/)

</div>

> **Project status:** Public development repository, not a published stable release. The Python research layer accepts an authorized local CSV. The browser demonstration contains exclusively fictional records. The existing GitHub Pages dashboard is live and serves fictional records only. The supplied original notebook and dataset are not included while their redistribution terms remain unresolved.

---

## Contents

| Foundation | Engineering | Quality & publication |
| --- | --- | --- |
| [Project overview](#project-overview) | [System architecture](#system-architecture) | [Testing and verification](#testing-and-verification) |
| [Problem statement](#problem-statement) | [Technology stack](#technology-stack) | [Accessibility](#accessibility) |
| [Objectives](#objectives) | [Repository structure](#repository-structure) | [Performance](#performance) |
| [Project at a glance](#project-at-a-glance) | [Quick start](#quick-start) | [Security and privacy](#security-and-privacy) |
| [Feature matrix](#feature-matrix) | [Data contract](#data-contract) | [Continuous integration](#continuous-integration) |
| [Research notebook](#research-notebook) | [Data preprocessing](#data-preprocessing) | [Deployment](#deployment) |
| [Interactive dashboard](#interactive-dashboard) | [Statistical methodology](#statistical-methodology) | [Documentation center](#documentation-center) |
| [Dashboard interaction guide](#dashboard-interaction-guide) | [Python API reference](#python-api-reference) | [Troubleshooting](#troubleshooting) |
| [Usage boundaries](#usage-boundaries) | [Worked examples](#worked-examples) | [FAQ](#faq) |
| [Design system](#design-system) | [Reproducibility](#reproducibility) | [Roadmap](#roadmap) |
| [Maintainer](#maintainer) | [Development workflow](#development-workflow) | [Release readiness](#release-readiness) |

---

## Project overview

Carbon Atlas brings together two related activities: local analysis of historical emissions data and interactive communication of analytical concepts in a static browser environment. Its research pipeline converts a wide country-year table into tidy observations, validates the expected indicator, reports missingness, and produces reproducible descriptive statistics. Its browser dashboard demonstrates how the same types of filters, comparisons and trend views can be presented without a server.

The central measure is **annual CO₂ emissions in metric tons per capita**. Per-capita measurements must not be interpreted as absolute national emissions, and an arithmetic mean across economies is not a population-weighted global average. The software treats these distinctions as part of its data and presentation contracts rather than as optional chart annotations.

The original project supplied for review was a Python notebook with a historical CSV. This repository extends the analytical intent with independently developed modules, a new local-input notebook, an explicitly fictional browser demonstration and automated checks. The original files are not represented as relicensed material.

### Who can use this project?

| Audience | Practical use |
| --- | --- |
| Data analysts | Inspect tidy observations, coverage, rankings and adjacent-year changes |
| Python developers | Explore modular validation and aggregation functions |
| Researchers and learners | Examine how missingness and weighting affect descriptive summaries |
| Visualization developers | Study a buildless interactive dashboard and accessible table alternatives |
| Repository maintainers | Reproduce CI, browser checks and publication gates |

The project is a descriptive analytical toolkit, not an emissions forecasting model, climate simulator, policy recommendation engine or authoritative live emissions database.

## Problem statement

Historical environmental datasets can contain incomplete country-year observations, incompatible units, repeated headers and different reporting coverage across years. A visualization can look convincing even when the calculation underneath it is not meaningful. For example, adding together country-level per-capita values cannot recover total global emissions. Treating an unavailable reading as zero creates an observation that the source never recorded. Comparing years without checking reporting coverage can confuse changes in the sample with changes in emissions.

Carbon Atlas addresses these issues through a validated analytical pipeline and explicit interpretation rules. It separates empirical inputs from the demonstration data, preserves unavailable observations, and reports the number of observed and possible records alongside grouped results.

## Objectives

| Objective | Implementation |
| --- | --- |
| Preserve the measurement unit | Validate the expected indicator label and display per-capita units |
| Improve data quality | Check schema, duplicate identifiers, duplicate year columns and invalid values |
| Maintain reproducibility | Reusable Python functions, documented inputs and a notebook execution test |
| Compare without misrepresenting totals | Unweighted means and medians, selected-year rankings and reporting coverage |
| Communicate missingness | Preserve nulls in tables, heatmaps and calculations |
| Support exploration | Year and region filters, search, comparison and CSV export in the fictional demo |
| Avoid infrastructure dependency | A local Python research path and a buildless static browser path |
| Prepare responsible publication | Scoped MIT software license, quality gates and a narrow Pages artifact |

## Project at a glance

| Dimension | Current implementation |
| --- | --- |
| Historical schema | 1990–2019 inclusive, 30 years |
| Research visualizations | Six views plus adjacent-year change analysis |
| Browser data | Six fictional economies, three fictional regions, 180 possible economy-year records |
| Synthetic record generation | Deterministic values; 170 observed and 10 missing across all years |
| Python target | 3.11 |
| Frontend | HTML, CSS, vanilla JavaScript and native SVG |
| Backend / database | Not required |
| Automated quality workflows | Analytics CI, Chromium browser verification, security audit |
| Deployment target | GitHub Pages, fictional static demo only |
| License | MIT for newly developed repository software and documentation |

The synthetic counts above are properties of the current demo generator, not statistics about the supplied historical CSV or global emissions.

## Feature matrix

| Capability | Research layer | Browser demo |
| --- | :---: | :---: |
| Historical annual trends | Yes | Yes |
| Region-level comparison | Yes | Yes, region filter |
| Selected-year ranking | Yes | Yes |
| Reporting coverage | Yes | Yes |
| Median calculation | Yes | Not displayed |
| Country-year heatmap | Yes | No |
| Two-economy comparison | API inputs | Yes |
| Adjacent-year percentage change | Yes | Not displayed |
| Search by name | DataFrame filtering | Yes |
| CSV export | Local Python operations | Fictional selection only |
| Geographic world map | Planned | Planned |
| Forecasting | Not implemented | Not implemented |

### Research capabilities

The input loader checks metadata, verifies the year columns and normalizes the source format. Coverage quantifies observed and missing records. The trend function returns the arithmetic mean, median and sample counts for annual or region-year groups. Rankings order available observations for a selected year. The heatmap matrix supports visual inspection of missingness, while changes calculates absolute and relative differences only where adjacent observations permit them.

### Browser capabilities

The web layer initializes a deterministic set of fictional records and updates the dashboard in response to native controls. It needs no backend, external chart package or runtime data API. The trend graphic has an equivalent HTML table; the selected-year table displays missing observations as unavailable rather than fabricating zero values.

## Research notebook

[Open the local research notebook](notebooks/carbon_atlas_local_analysis.ipynb)

The newly developed notebook uses the Python API directly and accepts an authorized local CSV. No real emissions values or executed outputs are embedded in the committed notebook. Its six analytical views cover the same broad analytical tasks as the supplied original project without redistributing its source cells.

| View | Visual form | Interpretation |
| --- | --- | --- |
| Annual trend | Line chart and coverage panel | Unweighted reporting-economy mean over time |
| Regional comparison | Horizontal bar chart | Reporting-economy means by region in one selected year |
| Regional historical trends | Multiple lines | Descriptive changes in regional means |
| Country-year heatmap | Masked color matrix | Distribution of annual values; missing cells masked |
| Highest observed economies | Horizontal bars | Up to 20 available per-capita values for the selected year |
| Regional leaders | Small-multiple bar charts | Up to five available economies per supplied region |

The notebook also exposes adjacent-year absolute and percentage changes in a table. Adjust the selected year and rerun the dependent cells to inspect a different annual ranking. Do not commit executed notebooks containing restricted source values.

## Interactive dashboard

[Open dashboard source](website/index.html) · [Browser implementation](website/app.js) · [Local preview instructions](website/README.md)

The dashboard adopts a dark environmental analytics design with green accents, compact statistics, native form controls and responsive panels. Every visitor is shown a fictional-data warning. The initial year is 2019, and all six fictional economies are available for exploration.

```mermaid
flowchart TD
    A[Carbon Atlas dashboard] --> B[Year and region filters]
    A --> C[Search]
    B --> D[Selection]
    C --> D
    D --> E[Reporting count and coverage]
    D --> F[Historical trend and table]
    D --> G[Selected-year leaderboard]
    D --> H[Fictional CSV export]
    A --> I[Independent economy selectors]
    B --> I
    I --> J[Selected-year comparison]
```

The chart and table are generated by JavaScript from the local fictional data. The live public dashboard serves the same fictional browser files. The committed banner is a branding illustration, not a measured emissions chart.

## Dashboard interaction guide

| Task | How to perform it | Expected behavior |
| --- | --- | --- |
| Change the year | Choose a value between 1990 and 2019 | Updates selected-year metrics, table and comparison |
| Filter a region | Choose Fictional North, South or East | Updates the selected subset and trend |
| Search an economy | Type part of its fictional name | Matches case-insensitively within the selected region |
| Compare two economies | Choose Economy A and B | Displays both selected-year values and A minus B when available |
| Inspect the chart values | Expand View trend data | Provides annual values and observed counts in a table |
| Export the selection | Activate Export fictional selection | Downloads the current year and filter subset as a CSV |
| Handle no results | Enter a nonmatching search | Empty table, unavailable metrics and disabled export |
| Navigate with keyboard | Tab from the top of the page | Skip link and focus outlines support native controls |

The comparison selectors are independent of the region and name filter; the selected year applies to both. The historical trend uses all years for the current region and name search, whereas the selected-year cards and ranking use a single year.

### Synthetic example

For 1990 with Fictional North selected, Aster has a fictional value of 8.00 and Birch has 4.00. Both observations are present, so the reporting count is two, coverage is 100%, and the arithmetic mean is 6.00. Comparing Aster against Birch gives a difference of 4.00.

These values are demonstration fixtures, not estimates for actual economies.

## Usage boundaries

| Supported | Outside the present scope |
| --- | --- |
| Local analysis using an authorized compatible CSV | Redistributing the supplied historical dataset without permission |
| Reproducible descriptive statistics | Treating unweighted means as world emissions |
| Fictional public browser demonstration | Claiming the dashboard shows observed historical values |
| Selected-year comparisons and coverage | Causal attribution, forecasts or policy evaluation |
| Verified desktop and mobile local Chromium checks | Claiming the Pages demo contains real emissions data |

## Design system

| Element | Design choice |
| --- | --- |
| Canvas | Deep green background |
| Panels | Elevated dark green surfaces with visible borders |
| Primary accent | Mint green for brand, selected information and focus |
| Typography | System font stack, responsive headline sizing |
| Layout | Fluid main column, adaptive metric cards and controls |
| Data presentation | Native tables, numeric alignment and textual missing-value states |
| Motion | No animation required to understand the data |
| Branding asset | [Local SVG banner](assets/banners/carbon-atlas.svg), no remote image required |

The design favors concise analytical labels, explicit units and a visible methodology statement over decorative complexity. It is intended to remain usable at wide and narrow viewport sizes.

---

## System architecture

The project separates data research, presentation and release infrastructure. Local research data never needs to be sent to the browser demonstration.

```mermaid
flowchart LR
    A[Authorized local CSV] --> B[Schema and value validation]
    B --> C[Tidy economy-year data]
    C --> D[Coverage and group statistics]
    C --> E[Rankings and matrix]
    C --> F[Adjacent-year changes]
    D --> G[Jupyter plots]
    E --> G
    F --> G
    H[Deterministic fictional generator] --> I[Client-side filters]
    I --> J[SVG trend and HTML tables]
    I --> K[Local CSV download]
    L[GitHub Actions] --> M[Tests and audit]
    M --> N[Manual Pages publication gate]
    N --> O[Allowlisted static files]
```

### Layer responsibilities

| Layer | Source | Responsibility |
| --- | --- | --- |
| Input and validation | src/analytics.py | Read, inspect and normalize compatible data |
| Analysis | src/analytics.py | Coverage, trends, ranks, heatmap and changes |
| Research presentation | notebooks/ | Six local plots and explanatory cells |
| Browser document | website/index.html | Semantic structure and controls |
| Browser styling | website/styles.css | Layout, responsive panels and focus states |
| Browser behavior | website/app.js | Fictional records, selectors, tables and export |
| Quality infrastructure | tests/ and .github/ | Regression tests, browser checks and audit |
| Documentation | docs/ and root Markdown | Data, methods, development and release constraints |

### Data processing sequence

```mermaid
sequenceDiagram
    participant U as Local researcher
    participant L as Input loader
    participant A as Analytics API
    participant N as Notebook
    U->>L: Authorized CSV path
    L->>L: Validate schema and duplicate year
    L->>L: Check identifiers, indicator and numeric values
    L-->>A: Tidy observations with nulls
    U->>A: Select analytical function
    A-->>N: Descriptive result and coverage
    N-->>U: Local plot or table
```

See [architecture documentation](docs/ARCHITECTURE.md).

## Technology stack

| Technology | Role |
| --- | --- |
| Python 3.11 | Core analytical runtime and tests |
| Pandas | CSV loading, reshaping, grouping and tabular operations |
| NumPy | Numeric checks and analytical array operations |
| Matplotlib | Local research plots |
| Seaborn | Heatmap visualization |
| Jupyter | Interactive reproducible research workflow |
| HTML5 | Semantic static dashboard |
| CSS3 | Responsive layout and accessible focus styling |
| JavaScript | Filtering, comparisons, SVG generation and export |
| Pytest | Analytical and notebook regression suite |
| Playwright / Chromium | Desktop and mobile browser verification |
| pip-audit | Known Python dependency vulnerability checks |
| GitHub Actions | Continuous verification and prepared publication |
| GitHub Pages | Intended static hosting target |

Dependency ranges are maintained in [requirements.txt](requirements.txt). Python 3.11 is intentional: a proposed NumPy 2.5.5 minimum was incompatible with that interpreter and was not accepted. Dependency ranges do not constitute a fully locked environment.

## Repository structure

```text
.
├── .github/
│   ├── workflows/
│   │   ├── ci.yml
│   │   ├── browser.yml
│   │   ├── security.yml
│   │   └── pages.yml
│   ├── ISSUE_TEMPLATE/
│   │   └── bug_report.md
│   ├── dependabot.yml
│   └── PULL_REQUEST_TEMPLATE.md
├── assets/
│   └── banners/
│       └── carbon-atlas.svg
├── data/
│   └── README.md
├── docs/
│   ├── API-REFERENCE.md
│   ├── ARCHITECTURE.md
│   ├── DEVELOPMENT.md
│   ├── DEPLOYMENT.md
│   ├── LICENSING.md
│   ├── METHODOLOGY.md
│   ├── RELEASE-BLOCKERS.md
│   └── TESTING.md
├── notebooks/
│   └── carbon_atlas_local_analysis.ipynb
├── src/
│   └── analytics.py
├── tests/
│   ├── test_analytics.py
│   ├── test_notebook.py
│   └── browser_check.py
├── website/
│   ├── index.html
│   ├── styles.css
│   ├── app.js
│   └── README.md
├── ACCESSIBILITY.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
├── RELEASE_NOTES.md
├── ROADMAP.md
├── SECURITY.md
├── SUPPORT.md
└── requirements.txt
```

The tree highlights the maintained implementation and documentation; hidden local input directories and generated files are not part of the public dataset. Repository configuration also includes .gitignore and .editorconfig.

## Quick start

### 1. Clone the repository

```bash
git clone https://github.com/brajesh31-dev/Global-CO2-Emissions-Analytics-and-Visualization.git
cd Global-CO2-Emissions-Analytics-and-Visualization
```

### 2. Create a Python environment

```bash
python -m venv .venv
```

Linux / macOS:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install and validate

```bash
python -m pip install -r requirements.txt
python -m pytest -q
```

### 4. Preview the fictional website

```bash
python -m http.server 8000 --bind 127.0.0.1 --directory website
```

Open http://127.0.0.1:8000 in a browser. This path needs no historical dataset or API key.

### 5. Run local research

Obtain a compatible CSV with appropriate usage rights, place it at data/raw/CO2_emission.csv in your local checkout, and open the notebook.

```bash
python -m jupyter notebook notebooks/carbon_atlas_local_analysis.ipynb
```

The original source CSV is intentionally absent from this repository. Tests create their own fictional input. You can supply a different path through CARBON_ATLAS_CSV or the Python loader argument.

## Data contract

| Column | Type | Meaning |
| --- | --- | --- |
| Country Name | Metadata | Economy display name |
| country_code | Unique metadata | Economy identifier |
| Region | Metadata | Supplied grouping category |
| Indicator Name | Exact expected label | CO2 emissions (metric tons per capita) |
| 1990 through 2019 | Numeric or missing | Annual per-capita measurement |
| 2019.1 | Optional duplicate column | Accepted only when equal to 2019 |

The loader expects no unrelated columns. Input names and grouping definitions are preserved as supplied. The expected annual schema has 30 years. A row lacking annual readings is retained as a metadata record, allowing the coverage summary to distinguish a registered economy from one that actually reports observations.

### Normalized output

| Field | Description |
| --- | --- |
| Country Name | Original display name |
| country_code | Economy identifier |
| Region | Grouping category |
| Indicator Name | Per-capita indicator label |
| year | Integer observation year |
| co2_per_capita | Numeric value or null |

### Validation outcomes

| Condition | Result |
| --- | --- |
| Required field missing | Reject |
| Unexpected column present | Reject |
| Conflicting duplicate year | Reject |
| Identical duplicate 2019 column | Keep one canonical year |
| Duplicate country code | Reject |
| Missing metadata | Reject |
| Unexpected indicator | Reject |
| Nonnumeric observation | Reject |
| Negative or infinite value | Reject |
| Missing annual value | Preserve |
| Observed zero | Preserve |

See [dataset setup](data/README.md) and [licensing scope](docs/LICENSING.md). The repository does not assert a source or dataset license for the separately supplied file.

## Data preprocessing

1. Load the CSV using the expected text encoding.
2. Check required fields and permitted columns.
3. Verify that a duplicate 2019 column agrees with the canonical year.
4. Check metadata presence, unique identifiers and the indicator name.
5. Convert the annual columns to numeric observations.
6. Reject negative and infinite values.
7. Reshape the table into a long economy-year format.
8. Convert the year to an integer and sort by country code and year.
9. Preserve missing values for downstream analysis.

```mermaid
flowchart TD
    A[Read wide table] --> B{Expected schema?}
    B -- No --> X[Validation error]
    B -- Yes --> C{Metadata and duplicate checks pass?}
    C -- No --> X
    C -- Yes --> D{Numeric values valid?}
    D -- No --> X
    D -- Yes --> E[Reshape to tidy records]
    E --> F[Retain nulls and observed zero]
    F --> G[Sort and analyze]
```

The pipeline does not impute unavailable observations. It does not merge population data or infer missing country metadata. Such transformations would require separate documented methodology and validation.

## Statistical methodology

### Coverage

For a selected group, let N be the number of possible economy-year records represented in that group and n the number with observed values.

```math
\mathrm{Coverage}=100\frac{n}{N}
```

When N is zero, a coverage percentage is undefined. The browser displays an unavailable marker for an empty selection.

### Unweighted reporting-economy mean

For n reporting economies with per-capita values x:

```math
\bar{x}=\frac{1}{n}\sum_{i=1}^{n} x_i
```

The mean assigns equal weight to each reporting economy. This is a descriptive statistic over that reporting set, not an estimate of average emissions per person worldwide. Median values provide a second descriptive statistic that is less sensitive to unusually high values.

A population-weighted mean would require compatible population data P and matching observations:

```math
\bar{x}_{w}=\frac{\sum_i P_i x_i}{\sum_i P_i}
```

That calculation is not implemented by the current pipeline. Summing x without population weights does not produce absolute global emissions.

### Adjacent-year changes

For observations from consecutive years:

```math
\Delta x_t=x_t-x_{t-1}
```

```math
\mathrm{PercentChange}_t=100\frac{x_t-x_{t-1}}{x_{t-1}}
```

Relative change is undefined for zero or absent baselines. Absolute change requires adjacent observed values. The software does not bridge missing intervening years.

### Ranking and interpretation

Rankings use a selected year and descending observed values, with country code as a deterministic secondary key. Ties are not assigned formal statistical ranks. Missing values are excluded from Python rankings, while the browser table retains unavailable entries after numeric values. A change in rank may reflect sample coverage and not just a change in an economy's value.

### Scope of inference

The current implementation supports descriptive comparisons only. It does not estimate uncertainty intervals, perform causal inference, forecast emissions, standardize a balanced reporting panel, or quantify the effects of policy interventions. See [methodology](docs/METHODOLOGY.md) for interpretation details.

## Python API reference

```python
from src.analytics import load_data, coverage, trend, rankings, heatmap, changes
```

| Function | Arguments | Output |
| --- | --- | --- |
| load_data | path | Validated tidy DataFrame |
| coverage | data | Summary dictionary |
| trend | data, regional=False | Annual/grouped mean, median, observed and possible |
| rankings | data, year, region=None, limit=20 | Selected observed rows |
| heatmap | data | Country-code by year matrix |
| changes | data | Adjacent-year changes appended to observations |

```python
data = load_data("data/raw/CO2_emission.csv")

quality = coverage(data)
annual = trend(data)
regional = trend(data, regional=True)
highest = rankings(data, 2019, limit=20)
matrix = heatmap(data)
year_changes = changes(data)
```

### Handling errors

```python
try:
    data = load_data("data/raw/CO2_emission.csv")
except FileNotFoundError:
    print("Provide a compatible authorized local CSV.")
except ValueError as exc:
    print(f"Validation failed: {exc}")
```

The API does not silently repair incompatible data. See [API reference](docs/API-REFERENCE.md).

## Worked examples

### Example 1 — Generate a fictional compatible CSV

This example allows the research pipeline to be exercised without the original data.

```python
from pathlib import Path
import pandas as pd
from src.analytics import YEARS, UNIT

rows = []
for code, region, base in [
    ("AAA", "Fictional North", 8.0),
    ("BBB", "Fictional North", 4.0),
    ("CCC", "Fictional South", 2.0),
]:
    record = {
        "Country Name": code,
        "country_code": code,
        "Region": region,
        "Indicator Name": UNIT,
    }
    record.update({str(y): base for y in YEARS})
    rows.append(record)

rows[2]["1990"] = None
path = Path("fictional-local.csv")
pd.DataFrame(rows).to_csv(path, index=False)
```

These rows are synthetic and must not be presented as real emissions. Remove the generated CSV after experimenting rather than committing it.

### Example 2 — Calculate a reporting-economy mean

```python
from src.analytics import load_data, trend

data = load_data("fictional-local.csv")
annual = trend(data)
print(annual.loc[annual.year.eq(1990)])
```

The expected mean for 1990 is 6.0, computed from two observed values (8.0 and 4.0), with one missing value. The observed count is two and the possible count is three.

### Example 3 — Compare coverage across regions

```python
regional = trend(data, regional=True)
regional["coverage_pct"] = 100 * regional.observed / regional.possible
print(regional[["Region", "year", "coverage_pct"]].head())
```

Coverage must accompany comparisons when the composition of reporting economies changes.

### Example 4 — Inspect rankings

```python
from src.analytics import rankings

print(rankings(data, 1990, limit=10)[
    ["Country Name", "Region", "co2_per_capita"]
])
```

The unavailable record does not appear in the Python ranking. If fewer than ten observations exist, fewer rows are returned.

### Example 5 — Identify undefined percentage changes

```python
from src.analytics import changes

results = changes(data)
undefined = results.loc[results.percent_change.isna()]
print(undefined[["country_code", "year", "percent_change"]].head())
```

First-year, missing-baseline and zero-baseline cases may yield undefined relative change. Do not replace undefined percentages with zero merely to make a chart easier to draw.

## Reproducibility

The test suite uses deterministic fixtures, and the browser generator does not call remote APIs. For a local empirical analysis, record the source URL and applicable license, retrieval date, file checksum, Python interpreter, installed dependency versions, input schema and analysis parameters. Preserve the local source data outside version control if the license does not allow redistribution.

```bash
python --version
python -m pip freeze
python -m pytest -q
```

Use the same environment when comparing numerical outputs. The Python dependency ranges allow compatible version updates, so exact long-term reproduction requires an additional environment lock or archived dependency manifest.

## Development workflow

1. Check the current main branch and applicable documentation.
2. Make focused changes without importing restricted data.
3. Add or update fictional regression fixtures.
4. Run Python, JavaScript and browser checks.
5. Update statistical interpretation and user documentation where behavior changes.
6. Verify the exact committed revision on GitHub Actions.

```bash
python -m pytest -q
python -m compileall -q src tests
node --check website/app.js
python -m pip install playwright==1.55.0
python -m playwright install chromium
python tests/browser_check.py
```

For the pinned Playwright CI environment, use Ubuntu 24.04. Some platforms require additional browser system libraries. See [development guide](docs/DEVELOPMENT.md).

---

## Testing and verification

### Verified baseline

The following evidence comes from commit [642cee3](https://github.com/brajesh31-dev/Global-CO2-Emissions-Analytics-and-Visualization/commit/642cee37a695561404d83bc0b4afdd4f028a369b), before the README enhancement. All three quality workflows also completed successfully on [87d14cb](https://github.com/brajesh31-dev/Global-CO2-Emissions-Analytics-and-Visualization/commit/87d14cb04c5af87186dd8544c532c396e54d0e78). The badges above report changing workflow status; these historical results are not a guarantee about later commits.

| Check | Result | Evidence |
| --- | --- | --- |
| Python regression suite | 10 passed, including notebook smoke test | [Analytics run 48842366915](https://github.com/brajesh31-dev/Global-CO2-Emissions-Analytics-and-Visualization/actions/runs/48842366915) |
| JavaScript syntax and Python compilation | Passed | [Analytics run](https://github.com/brajesh31-dev/Global-CO2-Emissions-Analytics-and-Visualization/actions/runs/48842366915) |
| Desktop Chromium | Passed at 1280 × 800 | [Browser run 48842366801](https://github.com/brajesh31-dev/Global-CO2-Emissions-Analytics-and-Visualization/actions/runs/48842366801) |
| Mobile Chromium | Passed at 375 × 812 | [Browser run](https://github.com/brajesh31-dev/Global-CO2-Emissions-Analytics-and-Visualization/actions/runs/48842366801) |
| Dependency audit | No known vulnerabilities reported | [Audit run 48842366749](https://github.com/brajesh31-dev/Global-CO2-Emissions-Analytics-and-Visualization/actions/runs/48842366749) |
| Restricted tracked paths | None detected by the configured check | [Audit run](https://github.com/brajesh31-dev/Global-CO2-Emissions-Analytics-and-Visualization/actions/runs/48842366749) |

### Test coverage matrix

| Scenario | Covered by |
| --- | --- |
| Count observations and missing values | test_analytics.py |
| Correct reporting-economy mean | test_analytics.py |
| Ranking and region filter | test_analytics.py |
| Distinguish zero from missing | test_analytics.py |
| Reject unsupported years and conflicting duplicate year | test_analytics.py |
| Reject negative input | test_analytics.py |
| Undefined change for zero baseline | test_analytics.py |
| Execute all new notebook cells with fictional input | test_notebook.py |
| Filter, search, comparison and CSV export | browser_check.py |
| Keyboard focus, viewport overflow and runtime errors | browser_check.py |

### Local versus live evidence

Local browser automation starts a temporary HTTP server. Passing those checks establishes behavior in the tested Chromium viewports, not successful public hosting. A live Pages deployment requires a separate verification of actual URLs, resources, subpath handling and console errors. Native GitHub CodeQL and secret-scanning alert status have not been established by the pip-audit workflow.

## Accessibility

Carbon Atlas uses native form controls with visible labels, a keyboard skip link, focus outlines, semantic headings, live status text and a tabular alternative to the trend graphic.

| Area | Current approach |
| --- | --- |
| Keyboard | Native controls and tested skip-link focus |
| Status | Reporting summary and comparison updates |
| Responsive design | Tested desktop and mobile widths |
| Nonvisual chart interpretation | Equivalent trend table |
| Missing values | Explicit text rather than color alone |
| Contrast and zoom | Manual evaluation remains required |
| Screen readers | Manual assistive technology testing remains required |

Automated browser checks do not establish WCAG conformance. See [accessibility](ACCESSIBILITY.md).

## Performance

The browser demonstration has no bundler, server database, API polling or remote chart library. It filters a small in-memory fictional dataset and updates native DOM elements. Python uses Pandas grouping and reshaping operations; larger input datasets may need separate profiling and memory optimization.

No Lighthouse score, benchmark throughput or latency claim is made without measurements. Future performance improvements should be evaluated against representative dataset sizes and target browsers rather than inferred from library choice.

## Security and privacy

See [Privacy](PRIVACY.md) for separate browser-demo and local research data boundaries.

The static demo requires no account, API token or real user records. CSV export creates a local browser download of fictional selections. The Python layer expects a local file; no external transmission is required for its analytical functions.

| Control | Purpose |
| --- | --- |
| Input schema and numeric validation | Reject malformed or incompatible observations |
| Local raw-data exclusions | Avoid accidental publication of supplied source data |
| Read-only CI permissions | Limit normal workflow access |
| Checkout credential persistence disabled | Reduce unnecessary credential exposure |
| Dependency audit | Identify known Python package vulnerabilities |
| Dependabot | Review proposed dependency updates |
| Restricted tracked-path check | Detect selected disallowed archive, key and source paths |
| Manual Pages publication gate | Avoid deploying a wider repository artifact |

The restricted path check is not a comprehensive secret scanner. The historical successful dependency audit is not a permanent assertion that dependencies are vulnerability-free. Consult [SECURITY.md](SECURITY.md) for reporting guidance.

## Continuous integration

| Workflow | Trigger | Responsibility |
| --- | --- | --- |
| [Analytics CI](.github/workflows/ci.yml) | main push, PR, manual | Python tests, compilation and JavaScript syntax |
| [Browser verification](.github/workflows/browser.yml) | main push, PR, manual | Chromium desktop and mobile regression |
| [Security audit](.github/workflows/security.yml) | main push, PR, schedule, manual | pip-audit and tracked-path inspection |
| [Pages publication](.github/workflows/pages.yml) | Explicit manual confirmation | Reverify and package fictional website only |

```mermaid
flowchart TD
    A[Commit on main] --> B[Analytics CI]
    A --> C[Browser verification]
    A --> D[Dependency audit]
    B --> E{Review all results}
    C --> E
    D --> E
    E -- Failure --> F[Investigate and fix]
    E -- Pass --> G[Eligible for release gate review]
    G --> H[Explicit Pages workflow dispatch]
    H --> I[Repeat quality checks]
    I --> J[Allowlisted static artifact]
    J --> K[Pages deployment and live verification]
```

Dependency proposals should not be merged solely because they are newer. Confirm compatibility with the supported interpreter, inspect the changed files and require passing checks. A previous pytest security finding was addressed by an upgraded requirement; the incompatible NumPy minimum was rejected. See [Actions history](https://github.com/brajesh31-dev/Global-CO2-Emissions-Analytics-and-Visualization/actions).

## Deployment

GitHub Pages hosts the fictional static dashboard. The prepared workflow requires an explicit confirmation input on main. Its verification job runs Python tests, dependency audit and browser checks. It packages only website/index.html, website/styles.css and website/app.js, along with a generated robots.txt.

The existing fictional deployment has been verified. Keep it as-is for docs-only changes; run the publication workflow again only after confirming the intended scope. Indexing remains disabled for the current demo. No Render instance, public API or Python kernel is deployed.

| Deployment requirement | State |
| --- | --- |
| Static dashboard implementation | Available |
| Local desktop and mobile verification | Historical baseline passed |
| Manual deployment workflow | Prepared |
| Pages source activation | Not confirmed |
| Live deployment and browser verification | Pending |
| Real-data website publication | Not authorized by current evidence |

See [deployment guide](docs/DEPLOYMENT.md). The expected repository project URL is not presented as a working demo until confirmed.

## Documentation center

| Document | What it covers |
| --- | --- |
| [Data setup](data/README.md) | Input format, local path and dataset boundaries |
| [Architecture](docs/ARCHITECTURE.md) | Research and browser separation |
| [Methodology](docs/METHODOLOGY.md) | Measurement units, missingness and weighting |
| [API reference](docs/API-REFERENCE.md) | Function behavior and data contracts |
| [Development](docs/DEVELOPMENT.md) | Local setup and engineering workflow |
| [Testing](docs/TESTING.md) | Regression and release verification |
| [Deployment](docs/DEPLOYMENT.md) | GitHub Pages and publication gates |
| [Licensing](docs/LICENSING.md) | Software versus external input rights |
| [Browser guide](website/README.md) | Local static preview |
| [Accessibility](ACCESSIBILITY.md) | Design measures and verification checklist |
| [Security](SECURITY.md) | Security reporting and safe handling |
| [Contributing](CONTRIBUTING.md) | Contribution requirements |
| [Support](SUPPORT.md) | Troubleshooting and issue-reporting guidance |
| [Changelog](CHANGELOG.md) | Unreleased changes |
| [Roadmap](ROADMAP.md) | Implemented and planned milestones |
| [Draft release notes](RELEASE_NOTES.md) | Candidate version and evidence |
| [Release blockers](docs/RELEASE-BLOCKERS.md) | Outstanding publication conditions |

## Troubleshooting

| Problem | Likely cause | Resolution |
| --- | --- | --- |
| CSV not found | Authorized local input not provided | Place it in data/raw or pass an explicit path |
| Unexpected schema | Missing or extra columns | Compare input headers with the data contract |
| Duplicate year conflict | Repeated year values differ | Resolve using source evidence, not arbitrary deletion |
| Unexpected indicator | Different measure or unit | Use a compatible input; do not relabel another measure |
| Negative or infinite reading | Invalid numeric observation | Investigate the source and correct only with evidence |
| Empty selected-year ranking | No observed records match | Check year, region and coverage |
| Percentage change missing | First year, absent value or zero baseline | Treat as undefined where appropriate |
| Browser preview does not open | Server not running or port unavailable | Start the server and choose a free port |
| Browser install fails | Unsupported OS or package server issue | Use the documented Ubuntu target; inspect logs |
| Notebook kernel not found | Python environment missing Jupyter kernel | Activate the environment and install dependencies |
| Actions status changes | New commit or dependency update | Inspect the workflow for the exact revision |
| Pages URL unavailable | Hosting not activated or deployed | Review deployment settings and actual workflow results |

## FAQ

**Does the browser show real historical emissions?** No. It uses six clearly labeled fictional economies. The Python notebook is the local research path.

**Can I use my own CSV?** Yes, if you are authorized to use it and it matches the expected schema, units and period.

**Why is the mean not called the global mean?** Economies have different populations. An unweighted reporting-economy mean does not represent a population-weighted global per-person statistic.

**Why not fill missing values with zero?** Zero is a recorded measurement; missing means the measurement is unavailable. They have different implications for coverage and statistics.

**Does the project require a server?** The static dashboard needs only a browser and static hosting or a local HTTP server. Python research runs locally.

**Can the notebook execute on GitHub Pages?** No. GitHub Pages serves static files and does not provide a Python kernel.

**Is the project already released?** A [v0.1.0 fictional analytics prerelease](https://github.com/brajesh31-dev/Global-CO2-Emissions-Analytics-and-Visualization/releases/tag/v0.1.0) is available. There is no stable release of the supplied notebook or dataset. The fictional-only Pages site is a separate demonstration.

**Can I redistribute the original dataset under MIT?** The repository software license does not grant rights to the external dataset. Establish its actual source terms first.

## Roadmap

| Milestone | State |
| --- | --- |
| Validated Python analysis | Implemented |
| Six-view local research notebook | Implemented and smoke-tested |
| Static fictional dashboard | Implemented and browser-tested on historical baseline |
| Project branding and README | Enhanced |
| Technical documentation | Available |
| Geographic explorer | Planned; requires compatible geographic data and mapping |
| Full accessibility assessment | Pending manual checks |
| Real-data provenance | Unresolved |
| GitHub Pages publication | Existing fictional-only deployment verified |
| Stable release | Pending |

Future work may add a properly licensed geographic boundary layer, verified country-code joins, population-weighted measures with compatible inputs, richer comparison views and independently measured performance. None of these extensions are represented as completed functionality.

## Release readiness

The proposed first candidate is v0.1.0, limited to newly developed software, local-input notebook and fictional dashboard. A full v1.0.0 release requires additional functionality and verified publication rights.

- [x] New analytical pipeline, notebook and static demo implemented.
- [x] MIT software license and scoped licensing documentation added.
- [x] Historical analytical, browser and audit baseline verified.
- [x] Draft release notes and manual Pages workflow prepared.
- [ ] Verify every required check on the final intended release commit.
- [ ] Confirm current native security alerts, open pull requests and final branch state.
- [x] Verify the existing fictional-only Pages deployment and its browser assets.
- [ ] Inspect final release source archives and applicable notices.
- [ ] Establish redistribution rights before including original materials.
- [ ] Publish the appropriately scoped release and verify its public links.

See [release blockers](docs/RELEASE-BLOCKERS.md) and [draft release notes](RELEASE_NOTES.md).

## Contribution and governance

Contributions should preserve the distinction between empirical analysis and fictional demonstrations, maintain explicit units, preserve missingness, and include appropriate test evidence. Report reproducible defects using fictional fixtures when possible. Do not upload private data, secrets or source materials whose redistribution terms are unknown.

Follow [CONTRIBUTING.md](CONTRIBUTING.md) and the repository's pull request template. For vulnerability reports, use the private channels described in [SECURITY.md](SECURITY.md).

## Maintainer

<div align="center">

**Brajesh Kumar**

Environmental data analytics · Python · Web development · Reproducible engineering

[![GitHub](https://img.shields.io/badge/GitHub-brajesh31--dev-181717?style=for-the-badge&logo=github)](https://github.com/brajesh31-dev)
[![Portfolio](https://img.shields.io/badge/Portfolio-brajesh31.com-16866F?style=for-the-badge)](https://brajesh31.com/)

</div>

Repository maintainer: Brajesh Kumar (GitHub: brajesh31-dev; branding handle: brajesh31). Maintenance attribution does not assert ownership of the separately supplied original notebook or dataset.

## License and third-party rights

Newly developed repository software and documentation are distributed under the [MIT License](LICENSE), copyright 2026 Brajesh Kumar, to the extent of the copyright holder's rights. External packages remain subject to their respective licenses. The separately supplied original notebook, dataset and restricted derivative outputs are not covered by this license and are not included. See [licensing scope](docs/LICENSING.md).

---

<div align="center">

**CARBON ATLAS**

*Explore responsibly. Compare accurately. Reproduce transparently.*

[Back to top](#global-co₂-emissions-analytics-and-visualization) · [Repository](https://github.com/brajesh31-dev/Global-CO2-Emissions-Analytics-and-Visualization) · [Documentation](#documentation-center)

</div>
