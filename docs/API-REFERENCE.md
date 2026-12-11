# Python API reference

Import from src.analytics.

| Function | Input | Result |
|---|---|---|
| load_data(path) | Compatible CSV path | Tidy validated DataFrame |
| coverage(data) | Tidy observations | Counts of economies, regions, valid and missing rows |
| trend(data, regional=False) | Observations and grouping flag | Annual or regional annual mean, median and coverage |
| rankings(data, year, region=None, limit=20) | Observations and selection | Descending observed values with deterministic tie ordering |
| heatmap(data) | Tidy observations | Economy-by-year value matrix |
| changes(data) | Tidy observations | Adjacent-year absolute and percentage changes |

load_data rejects unexpected schemas, duplicate country codes, missing metadata, incompatible indicator labels, negative values and infinity. The default path is local data/raw/CO2_emission.csv. rankings rejects unsupported years and nonpositive limits. Missing values propagate through calculations; percentage change is unavailable for a zero baseline or nonadjacent observation. See METHODOLOGY.md for interpretation and limitations.
