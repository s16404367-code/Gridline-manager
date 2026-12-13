# GRIDLINE — engineering preview, NOT READY

GRIDLINE is the internal codename; no public name has been selected in this handoff. This package is a **work-in-progress technical preview**, not a completed V1.0, legal clearance, platform approval or submission. It is supplied so the source and progress are recoverable while the remaining work is completed. Start with `KNOWN_LIMITATIONS.md`, `TEST_RESULTS.md`, and `SOURCE_PROJECT/docs/ACCEPTANCE_LEDGER.csv`.

## Run the prepared static preview locally

1. Extract the entire ZIP.
2. In a terminal, enter `GITHUB_PAGES_DEPLOYMENT` and run:
   ```sh
   python3 -m http.server 8000
   ```
   On Windows, use `py -m http.server 8000` if `python3` is unavailable.
3. On the same computer, open `http://localhost:8000/`. Stop the server with Ctrl+C. Do **not** open `index.html` using `file://`.
4. Browser-local progress is saved on that browser/origin. Export a backup from Settings before clearing site data. Existing careers need explicit confirmation before replacement.

## Rebuild from source

Install Node.js **20.11 or later**, npm **10 or later**, and Python 3. From `SOURCE_PROJECT`:

```sh
npm ci --ignore-scripts --no-audit --fund=false
npm test
npm run build
npm run check
python3 -m http.server 8000 --directory dist
```

Open `http://localhost:8000/`. `npm ci` needs access to the package registry or a pre-populated npm cache. Playwright/Chromium are separate optional test tools and are not installed by these commands. There are no installed dependencies, cache folders, source role ZIPs or credentials in this package.

## GitHub Pages and CrazyGames

`GITHUB_PAGES_DEPLOYMENT` contains the **contents** of the standalone static build and uses relative paths. A Pages workflow would put those contents at the root of the selected publishing branch and enable Pages for that branch. Root and repository-style subpath hosting were tested locally, not on your account. **GitHub Pages may expose the site publicly, even for a private repository. Do not publish this preview until the unresolved content/rights review is complete.** No publication or account action has been taken.

CrazyGames build modes and their limits are in `PLATFORM_REQUIREMENTS_VERIFIED.md`. No submission, authenticated Preview, live ads or cloud-sync approval is claimed.

## Package map

- `SOURCE_PROJECT/` — full tracked source, lockfile, tests and criterion ledger at commit `a0d6e1a46c4ce01fc6117de6c565ddac5ab2c76e`; `.git` and installed dependencies are intentionally absent.
- `GITHUB_PAGES_DEPLOYMENT/` — standalone static preview, not a separate product.
- `04_TEST_EVIDENCE/` — selected actual logs, machine-readable reports and screenshots; older calibration is identified by source hash.
- `WHAT_IS_COMPLETE.md`, `KNOWN_LIMITATIONS.md`, `TEST_RESULTS.md`, `CHANGELOG.md`, `NAME_RESEARCH.md` — implementation, evidence and next steps.
- `THIRD_PARTY_AND_ASSET_LICENSES.md`, `THIRD_PARTY_LICENSES/`, and `SOURCE_PROJECT/docs/provenance/` — attribution, lineage and open rights issues.

The earlier Drive originals were preserved; they are not included in this ZIP. No qualified legal opinion, ratings decision, independent QA sign-off or official platform acceptance is represented here.
