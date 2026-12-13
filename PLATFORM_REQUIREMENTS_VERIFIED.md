# CrazyGames — official documentation checked 12 December 2026

This is a technical preparation note, **not** a platform certification or permission to publish. No account, listing or submission was changed. Recheck the official pages before any submission.

| Official source | Relevance and current evidence boundary |
|---|---|
| https://docs.crazygames.com/requirements/technical/ | Relative paths and platform package limits; standalone build is 73 files / 1,200.8 KiB. Initial transfer, live platform environment and target hardware are not measured. |
| https://docs.crazygames.com/requirements/gameplay/ | Playability, legibility and fullscreen/cross-promotion constraints; only selected Chromium viewports have been checked. |
| https://docs.crazygames.com/requirements/ads/ | Respect SDK ad availability, noninterruptive placements, interaction/audio handling, clear optional choices and no unwanted chain. Basic-safe build hides the optional reward. Live placement review remains open. |
| https://docs.crazygames.com/sdk/intro/ | SDK v3 initialization is awaited in platform variants; real authenticated Preview remains untested. |
| https://docs.crazygames.com/sdk/game/ | Loading/gameplay lifecycle and platform mute handled in mock/local demo; real portal behavior not established. |
| https://docs.crazygames.com/sdk/video-ads/ | Reward is granted only on completion callback, not error/promise alone; tested with mocks, not live fill. |
| https://docs.crazygames.com/sdk/data/ | Platform builds use the SDK Data module; Progress Save configuration, cloud behavior, actual quota and interruption need authenticated testing. |
| https://docs.crazygames.com/requirements/game-covers/ | Cover/video requirements need owner review; supplied artwork and titles are not cleared for submission. |

`npm run build -- --mode crazygames` creates the Basic-safe test build; `crazygames-full` opts into the cosmetic reward and `sdk-test` requests the SDK local demo. Follow each with `npm run check -- --sdk`. `npm run build` alone produces the standalone static site. The game-side five-minute cooldown is a conservative product rule, not evidence of platform ad delivery. The owner decides separately whether and when to submit.
