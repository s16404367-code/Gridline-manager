# Test results and evidence

**Verdict: NOT READY.** This report describes actual internal engineering runs, not independent QA, human playtesting, legal or platform approval. Source commit: `a0d6e1a46c4ce01fc6117de6c565ddac5ab2c76e`. Commands were executed in an isolated Linux x86-64 sandbox with Node 20.20.2, npm 10.8.2, Python 3.13.18, Playwright 1.63 and Chromium 155.0.8059.12. This is not the owner's low-end device.

| Check | Observed result | Evidence |
|---|---|---|
| `npm test` | 244/244 tests, 44 files passed | `04_TEST_EVIDENCE/final-a0d6e1a/unit-full.log` |
| Standalone, `crazygames`, `crazygames-full`, `sdk-test` builds and corresponding `npm run check` | 4/4 passed; standalone 73 files, 1,200.8 KiB | `04_TEST_EVIDENCE/final-a0d6e1a/build-*.log` and `check-*.log` |
| Serial Chromium scripts over local HTTP | 18/18 passed, including save/corruption, weather/pit calls, practice, qualifying, timing, season and assets | `04_TEST_EVIDENCE/final-a0d6e1a/browser/summary.txt` and per-script folders |
| Ten-round Chromium season | Countback independently recomputed by test, six review blocks, contract reload and S2 round 1 passed; no console/page errors reported | `.../browser/completion_season_browser/completion-season-browser.json` |
| Fresh-career save protection | One-click new player; valid/corrupt save confirmation and cancellation; last-good backup after confirmed valid replacement | `.../browser/completion_quick_start_guard_browser/` |
| Static HTTP root and repository-like subpath | Both passed; 120-sample worker completed and standalone SDK requests were zero | `.../static-host/static-host-results.json` |
| SDK integration test | 12/12 local/mock/official-local-demo groups passed, including error, mute, cooldown, season and optional-reward cases | `.../platform/browser-results.json` |
| Clean source preflight | `npm ci`, production build/check and recursive byte comparison with supplied static folder passed | `04_TEST_EVIDENCE/clean-preflight/` |
| Wet stop intervals | 340 forced-wet races / 6,800 cars, simulation defaults: no consecutive stops within five laps; shortest interval six (all stops, not causal attribution) | `04_TEST_EVIDENCE/final-a0d6e1a/weather-stop/` |
| Forecast calibration | 80/80 cases ≥80% coverage, min per-driver 87.5%, min rank 81%, max one-sided tail 12.5%; same engine, 120 planner/200 evaluation seeds | `04_TEST_EVIDENCE/committed-54ed8fe/calibration/` |
| Strategy diversity diagnostic | 17,900 paired plan-races; max tied-best shares rain 68.42%, SC 55.17%, VSC 52.63%, all affected 47.60%; ties count for all and plan eligibility varies | `.../committed-54ed8fe/dominance/` |
| Four starting situations, five seeds each | Top five within two seasons: Underdog 2/5, other three situations 5/5 each; observed serialized saves 362,983–452,378 bytes under scripted policy | `.../committed-54ed8fe/neutral-career/` |
| Observed-trend radar diagnostic | 70,000 lap snapshots; five-lap crossover recall 26.87%, re-wetting recall 6.87%. Same weather generator; weak early warning is a blocker, not a pass | `.../committed-54ed8fe/radar/` |

The simulation diagnostics used clean commit `54ed8fe889b11fe9481415482cc323750844fd3b`. The final source differs in preview/radar copy, tests and documentation; `RUNTIME_IDENTITY_COMPARISON.txt` records no changes in simulation, career, data or platform directories. These diagnostics are not independent validation, and do not replace rerunning after simulation changes.

The prior red tests, historical role reports and original archives remain in the protected workspace; this ZIP includes selected final logs and evidence rather than the original role archives. `WORKSPACE_SETUP_HISTORICAL.md` describes initial setup, not the final source identity. Actual human pacing, cross-browser/device, 60-minute soak, authenticated SDK Preview, cloud quota, legal/licensing and independent release acceptance are not established.
