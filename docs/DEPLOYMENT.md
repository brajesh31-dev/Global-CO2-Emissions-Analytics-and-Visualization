# Deployment guide

## Supported target
GitHub Pages is the intended static deployment target. It can serve HTML, CSS and JavaScript but cannot execute Python or Jupyter. The website currently uses fictional records only. There is no live deployment claim.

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
The workflow `.github/workflows/pages.yml` requires an explicit `confirm_scope` input on main. Enable GitHub Actions as the Pages source in repository settings before dispatch. The verification job runs tests, audit and Chromium checks before copying only index.html, styles.css and app.js to the artifact, with indexing disabled. It does not publish the raw data, original notebook or research outputs. The workflow has been prepared, not dispatched or verified. Do not claim a live site until deployment and live browser tests pass.
