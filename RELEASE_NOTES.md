# Release candidate notes — v0.1.0

Status: draft, not tagged or published. Proposed scope: independently developed analytics software, local-input research notebook, and clearly labeled fictional static demonstration. A stable v1.0.0 for the full original project is not ready.

## Included
- Validated 1990–2019 per-capita emissions input contract, missing-value preservation and duplicate-year checks.
- Annual and regional descriptive statistics, rankings, heatmap and adjacent-year changes.
- Newly developed Jupyter notebook with six analytical visualizations and no stored outputs.
- Static fictional dashboard with filters, comparison, trend, coverage and CSV download.
- Project documentation, MIT software license and automated quality checks.

## Verified baseline
Commit 642cee37a695561404d83bc0b4afdd4f028a369b:
- Analytics CI 48842366915: 10 passed, including the notebook smoke test on fictional records.
- Browser verification 48842366801: desktop 1280x800 and mobile 375x812 passed.
- Security and dependency audit 48842366749: no known vulnerabilities found by pip-audit; restricted tracked-path check passed.

These are historical results. Repeat the required checks for the actual release tag and deployment commit.

## Excluded and remaining gates
The supplied original notebook, raw CSV and unauthorized derived exports are excluded. The fictional demo does not establish actual emissions trends. The software license does not license external inputs. No real geographic map, live Pages verification, native alert verification or full accessibility conformance is claimed. Verify final branch cleanup, settings, archive contents and live deployment before publishing. See docs/RELEASE-BLOCKERS.md.
