# Testing and verification

## Python
Run `python -m pytest -q` from the repository root. The public test fixtures are fictional and require no external data. Tests cover coverage, unweighted means, rankings, regional filters, zero versus missing values, year validation, conflicting duplicate columns, invalid negative values and zero-baseline percentage changes.

## Browser
Serve `website/` on localhost. Verify year selection, region filtering, search, empty states, comparison, export, keyboard focus and table accessibility at desktop and mobile sizes. Verify that CSV headers explicitly identify fictional data and that blank values are preserved.

## Release gates
Check exact commit CI status, browser console, accessibility findings, dependency audits, source archive contents and deployment URL. Record actual outcomes and any limitations. A passing local test on a different revision does not establish final CI success.


## Publication-boundary regression

The same browser test can build the fictional Pages artifact or inspect the
live project subpath after an approved deployment. Both paths compare all
four served files byte-for-byte, require the fictional-data and indexing
notices, reject outside requests, and exercise selection, comparison and CSV
export at desktop and narrow widths. The notebook test uses synthetic rows;
it does not download the original dataset or persist notebook outputs.
