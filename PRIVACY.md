# Privacy and local data boundaries

Carbon Atlas has two separate modes. The hosted dashboard displays generated fictional records. The Python and Jupyter tools process a CSV only when the operator supplies an authorized file locally. The website does not accept uploads, and the public demo does not read the local research directory.

| Activity | Data boundary |
| --- | --- |
| Open the fictional dashboard | GitHub Pages serves static files. The project does not add analytics, an account, or an external data API. Hosting and network providers can retain their own request logs. |
| Filter, compare or search the fictional records | Controls change the current page and do not upload the filter or store a profile. Browser history and caches are controlled separately by the browser. |
| Export the fictional view | The page explicitly downloads a CSV from the selected year and filter. Missing observations stay blank. The browser controls where the file is saved. |
| Read an authorized CSV in Python | Access depends on the local OS and workspace. The source file is outside the repository; this operation does not authorize redistribution. |
| Run or share a notebook | Notebook outputs, cell text and exported charts may include data, identifiers or local paths. Review them before opening a PR or sharing the artifact. |

For public bug reports, reproduce from the synthetic tests or describe what happened on the fictional demo. Do not attach the supplied original notebook, real CSV, saved output from a restricted dataset, credentials or machine-specific access paths. If an issue can only be reproduced using restricted data, report a fictional row with the same schema and missingness pattern instead. See [dataset setup](data/README.md), [licensing scope](docs/LICENSING.md) and [security](SECURITY.md).
