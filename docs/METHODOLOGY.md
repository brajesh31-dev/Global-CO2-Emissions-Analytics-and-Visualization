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
