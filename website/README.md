# Static analytics demonstration

Serve this directory with `python -m http.server 8000 --directory website` from the repository root and visit http://localhost:8000.

The dashboard uses only deterministic fictional records and has no external requests. It supports year and region filters, search, an unweighted trend, a comparison of two fictional economies, a ranking table and CSV export. The trend has an equivalent HTML table. Missing values are displayed as unavailable. No original dataset is embedded. Search indexing is disabled until the release scope is settled.

The world map, real-data export and real-data deployment are not implemented. Verify desktop, mobile, keyboard interaction, and downloaded content before release.
