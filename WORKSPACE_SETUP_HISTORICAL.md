# GRIDLINE workspace and skills setup

Verified 2026-12-12. Environment is an isolated Debian 13 cloud container, not the owner's Windows laptop: x86-64, ~1.9 GiB RAM, ~20 GiB workspace filesystem. Node v20.20.2, npm 10.8.2, Python 3.13.18, git 2.47.3. Python Playwright with Chromium 153.0.8010.12 launches; Firefox and WebKit executables are unavailable. Real low-end laptop/Edge/Safari tests are not implied.

## Read/write and original preservation
The exact Drive folder was listed recursively, and a new `GRIDLINE_MASTER_COMPLETION` folder was created without changing originals. Source and role archives were downloaded and copied to `00_SOURCE_EVIDENCE/originals`; archive MD5 values were matched against Drive metadata and extraction rejected traversal/symlink members. The previous v02 integrated archive, the v03 Role 09 source, Role 11 overlay, Role 13 reports and available departmental ZIPs were retained. The original public prototype was cloned at 6e594141cc1dd5dfca9b1360be006ae1840e1d6e.

## Reproducible project setup
The authoritative working source is `02_SOURCE_PROJECT/`: Role 09 v03, baseline local git commit c3a0d1b97a06a9ca7cdf53f13359f3bb10d6feb1. The Role 11 v03 overlay was applied only after its before/after SHA-256 preflight, at commit 366873181987b358e8ec3dde2806dfd1d2c5023c. No existing Drive files were overwritten.

```
cd 02_SOURCE_PROJECT
npm ci --ignore-scripts --no-audit --fund=false
npm test
npm run build
npm run check
npm run dev -- --host 0.0.0.0
```

The Node dependency install is lockfile-based and project-local; install lifecycle scripts were disabled. Initial integrated baseline: 77 unit tests, production build and build checker passed; see `04_TEST_EVIDENCE/baseline-*.log`. Passing these checks does not certify product completeness.

## Skills (official projects, local copies, licences checked)
- Addy Osmani / Federico Bartoli `https://github.com/addyosmani/agent-skills`, commit `57d90c8b288b6d87787e6451f24af6e095ef4488`, MIT: cloned and relevant workflows copied under `.agents/skills/` with licence. Applied spec → plan → incremental work → tests → review; no Arena native auto-discovery is claimed.
- Leonxlnx `https://github.com/Leonxlnx/unlazy`, commit `16671491f6679ad9378f52604d3bc2415b4120c7`, MIT: cloned with gate checker and templates; use a project acceptance ledger, reviewed commands and honest evidence. No hooks installed.
- Dietrich Gebert `https://github.com/DietrichGebert/ponytail`, commit `4b36f09c2754e7663f93afe1ee8b79b684e59356`, MIT: cloned and project-local instruction copied; inspect existing call sites and reuse code, add tests for nontrivial changes, do not cut safety or accessibility.
- Graphify Labs `https://github.com/Graphify-Labs/graphify`, commit `464e551a0dea57f821965c5b2085ab0aa99dfc53`, Apache-2.0: cloned and official `graphifyy==0.9.129` installed in a project-local venv (~196 MiB, excluded from release). The generic project skill registration is for cross-framework reuse, not proof of native Arena routing. AST mapping is local; no LLM/API credentials used. Logs/maps are under workspace setup / graphify-out.

For resumption recreate the venv: `python3 -m venv 01_WORKSPACE_SETUP/.venv-graphify && 01_WORKSPACE_SETUP/.venv-graphify/bin/pip install 'graphifyy==0.9.129'`. Review package integrity and licences when reproducing; a version pin is not a hash-locked transitive environment. No global, privileged or hook installation was performed.
