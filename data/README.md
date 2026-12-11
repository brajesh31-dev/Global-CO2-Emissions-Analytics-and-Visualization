# Dataset setup
The supplied CSV is not included in this public repository because its redistribution terms have not been established. Use a locally obtained authorized dataset at `data/raw/CO2_emission.csv`.

The expected columns are Country Name, country_code, Region, Indicator Name and one column per year from 1990 through 2019. The indicator must be CO2 emissions (metric tons per capita). Missing observations remain null. An identical duplicate 2019 column is accepted; conflicting duplicates are rejected.

No dataset license or source attribution is asserted until the provenance is confirmed. Tests use fictional records rather than the supplied dataset.
