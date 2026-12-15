# Deployment guide

## Supported target
The [live Carbon Atlas demo](https://brajesh31-dev.github.io/Global-CO2-Emissions-Analytics-and-Visualization/) uses fictional records only and retains noindex. The existing dashboard was observed loading and filtering correctly. GitHub Pages serves static HTML, CSS and JavaScript, not Python or Jupyter. This observation does not establish that the current source commit has been deployed.

## Local preview
From the repository root run:

```bash
python -m http.server 8000 --directory website
```

Open http://localhost:8000. Use the automated Chromium checks and review console output, keyboard focus, CSV exports, and narrow-screen overflow.

## Publication gate
Before enabling Pages, verify the intended publication scope, the contents of the website directory, all required checks on the exact deployment commit, and the absence of restricted materials. The fictional demo must retain its explicit synthetic-data warning. Real-data publication requires source and dataset permissions.

## Release verification
Confirm successful Pages build and deployment, then check the actual public URL on desktop and mobile. Verify relative assets under the repository subpath. Record the final commit, run IDs, URL and limitations. Keep noindex until indexing is explicitly appropriate.

## Prepared manual workflow
The workflow `.github/workflows/pages.yml` requires an explicit `confirm_scope` input on main. Enable GitHub Actions as the Pages source in repository settings before dispatch. The verification job runs analytics tests, dependency audit and Chromium before staging only `index.html`, `styles.css`, `app.js` and a generated `robots.txt`. The builder rejects symlinked input and requires both the fictional-data warning and HTML noindex. It never copies the original notebook, raw dataset, package files, research output or repository root. The post-deploy job compares all four served files to the checked-out fictional artifact and checks the project subpath at desktop and narrow widths. This maintenance pass does not dispatch a new deployment or authorize publication of source data.

### Inspect exactly what would be deployed

```bash
python tests/browser_check.py --build-artifact /path/to/fresh/fictional-site
python tests/browser_check.py
```

The first command stages an allowlisted directory and fails if the destination already exists. The second serves a fresh copy on a loopback project subpath, blocks outside requests and checks keyboard access, filtering, fictional CSV export and exact file bytes. To check a separately approved live deploy against its source checkout, run `python tests/browser_check.py --live`. A passing local check alone is not evidence of live availability.
