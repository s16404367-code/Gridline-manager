# Implemented and internally exercised

These are engineering observations, **not a declaration that all P0 acceptance criteria passed**. See the 110-row acceptance ledger for exact gaps.

- A team-principal weekend flows through management, practice, two-run qualifying, per-car tyre/stop and push choices, lap-by-lap races, pit-wall calls, debrief and progression.
- Ten rounds, points/countback, sponsor objectives, budget and car development, six-block season review, driver contracts and a Season 2 start are implemented. An automated Chromium run completed ten rounds and independently recomputed its countback, then checked contract reload and Season 2 round 1.
- Repairs, wing damage, team orders, weather and safety-car calls, decisions and defaults, race timing/text information, forecasts and debrief ledgers have targeted automated tests. Some legacy/missing snapshots cannot honestly supply counterfactual bands.
- Fictional non-purchasable team cash is used. The R&D under-delivery label is tied to the displayed lower bound. Debrief factors have an explicit residual/tolerance check.
- Local browser saving, validation, last-good backup, import/export, corrupt-save recovery and size-triggered old-history pruning are implemented. New-career replacement requires confirmation; first-time quick entry is one click.
- Responsive UI, keyboard/focus support, reduced-motion settings, two locally hosted fonts, optional audio and a Credits & Privacy panel are present. Selected, not exhaustive, accessibility and viewport checks have run.
- The standalone static build and separate CrazyGames test variants build. SDK callbacks, optional noncompetitive cosmetic reward and cooldown have local/mock/demo tests; no authenticated platform approval is implied.
- Review-only real-circuit drawings were removed from runtime and replaced by provisional mathematical fictional concept art. Existing calendar keys remain compatible, which leaves historic real-venue identifiers in source/save data and keeps the identity criterion open.
