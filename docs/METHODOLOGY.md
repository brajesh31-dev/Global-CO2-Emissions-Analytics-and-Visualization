# Statistical methodology
The indicator is annual CO₂ emissions in metric tons per person, as labeled in the supplied CSV. Its source, definition boundaries, and revisions are not independently established. Arithmetic mean across reporting economies is descriptive, not a global per-person statistic. A population-weighted estimate would require matching population figures and consistent indicator definitions. Never sum per-person values and label them total emissions.

For each year or region-year, the mean and median exclude missing values and the observed/possible counts describe coverage. The reporting panel varies over time; neither causation nor changes in aggregate emissions can be inferred from these charts. The selected-year ranking uses descending numeric values with country code as a deterministic tie-break; exact ties are not assigned distinct statistical ranks. Annual changes require adjacent observed years; relative change is undefined for a zero baseline. The heatmap masks missing entries, retaining genuine zeros. The original geographic categories are retained as supplied, without claiming they are continents.


## Profile keys and missing observations

The CSV loader retains identifiers as text, including leading zeroes. It
trims the metadata fields before validating them, rejects whitespace-only
metadata and rejects country codes that collide after trimming. This avoids
counting the same economy twice because of invisible formatting differences.
Missing measurement cells remain missing; an observed zero is distinct from
a missing observation and remains in coverage counts.

## Work through a changing coverage example

The [fictional dashboard](https://brajesh31-dev.github.io/Global-CO2-Emissions-Analytics-and-Visualization/) provides a useful test: choose **Fictional North**, leave the search field empty, then compare 2003 with 2004. Select Aster and Birch in the separate comparison panel to inspect the two rows.

| Selected year | Aster | Birch | Observed / possible | Unweighted mean of observed rows |
| --- | ---: | ---: | ---: | ---: |
| 2003 | 6.57 | 4.78 | 2 / 2 | 5.675 before display rounding |
| 2004 | 6.46 | Unavailable | 1 / 2 | 6.46 |

The average rises even though the one economy measured in both years falls from 6.57 to 6.46. The 2004 average no longer includes the lower-valued second row. This is a coverage change, not evidence that either economy's emissions increased. The example illustrates a calculation using fictional data and is not a statement about any real place. Compare the trend table's observed counts and look at the two rows before interpreting a line or ranking.

The comparison controls are independent of the region and name filters. They use the selected year, but they compare the explicitly selected economies even if those economies are outside the current table filter. If either observation is missing, the difference is unavailable. The download applies only to the filtered rows in the selected year. In the exported fictional CSV, Birch's 2004 value is empty rather than zero.

```mermaid
flowchart TD
    Pick["Choose a year and comparison group"] --> Coverage["Check observed and possible row counts"]
    Coverage --> Same{"Comparable reported rows?"}
    Same -->|No| Qualify["Report coverage change and compare common rows separately"]
    Same -->|Yes| Describe["Describe the change in the same observed panel"]
    Qualify --> Units["Keep the original per-person unit and population weighting caveat"]
    Describe --> Units
```

## Report a comparison with the right denominator

Keep country codes and source reporting regions with the extracted observations. If comparing years in an authorized local dataset, first identify the same reporting economies for both years and identify any changes in methodology or definitions. Report the coverage before and after applying this comparison; a common panel estimates change for that panel, not for excluded economies or the world.

- An individual entry is metric tons **per person**. A population-weighted average would need comparable population for the same location and year.
- An observed zero may be included in a mean and a coverage count. A blank entry must not be treated as zero. A percentage change is undefined when the previous comparable value is zero.
- Ranks describe the specified year, group and observations. Changing the population of reporters changes the ranking context independently of what an economy reported.
- For an authorized real-data report, record the exact source, release date, dataset version, definitions and allowed uses outside the public dashboard. Do not treat these examples or the upstream schema as provenance for the supplied CSV.
