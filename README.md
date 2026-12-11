# Global CO₂ Emissions Analytics and Visualization

A Python and Jupyter-based project for exploring historical annual carbon dioxide emissions per capita, with a planned static GitHub Pages dashboard.

## Development status
This repository contains the independently developed analytical pipeline. The supplied original notebook and dataset are retained in the local review archive pending confirmation of redistribution permissions. This is not a published dataset, a finished dashboard, or a stable release.

## Methodology
- Validate expected country, region, indicator and year fields.
- Preserve missing observations rather than treating them as zeros.
- Compare annual emissions in metric tons per capita.
- Report unweighted means across reporting economies, not total global emissions.
- Rank economies by a selected year; calculate adjacent-year changes.

## Getting started
Install the dependencies in a Python virtual environment. Supply an authorized compatible CSV at `data/raw/CO2_emission.csv` locally, or pass its path to `src.analytics.load_data`.

```bash
python -m pip install -r requirements.txt
python -m pytest -q
```

## Roadmap
Corrected notebook, interactive visualizations, technical documentation, CI, accessibility, security checks and GitHub Pages deployment will be completed before a versioned release.

## Licensing
No license is asserted over the original notebook or dataset pending verification of rights. No public release has been made.
