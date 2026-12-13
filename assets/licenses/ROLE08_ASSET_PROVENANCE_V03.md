# Pit Gap — V03 Asset Licenses & Attribution

**Role 08 · V03 · 11 December 2026**  
This is a production provenance record, not legal advice, an exclusivity warranty, trademark clearance, a human originality review, or publication approval. The complete file-by-file record with SHA-256 hashes is `ASSET_LEVEL_PROVENANCE.csv`.

## 1. Rights summary

| Asset family | Files | Provenance and use | License / attribution action |
|---|---|---|---|
| Cover art | `assets/covers/pit-gap-cover-{landscape,portrait,square}.{svg,png}` | V02 original geometric cover compositions, title area replaced with owner-selected `PIT GAP` outlined wordmark; PNGs rendered from these V03 SVGs. The wordmark outline is derived from Space Grotesk. | Include the Space Grotesk OFL notice with the font files. No platform logo, stock image, photo, or CTA is intentionally embedded. Portal rules and final cover acceptance remain subject to CrazyGames review. |
| Pit Gap mark, UI sprites, mascot, trophy, tyre symbols, team badges, sponsor marks, and 20 driver portraits | `assets/images/**` | Carried forward from the prior Role 08 V02 authored vector set; SVG text/metadata rebranded where needed. Portraits and sponsor marks are fictional/anonymous placeholders, not named people or cleared commercial identities. | No third-party artwork source is identified in the V02 ledger. V02’s source ledger describes these as original project vector assets. Human similarity/content review has not been completed for V03. |
| Status / chart legend sprite | `assets/images/ui/pit-gap-status-icons.svg` | New geometric/vector symbols and hatch patterns authored for V03 in the Role 08 production script. | No external image, stock, or icon-library source intentionally used. All status meanings must still be paired with live text; color is supplementary. |
| Map geometry templates | `review/maps_unassigned/layout-01.svg` … `layout-10.svg`; `review/maps_unassigned/layout-data.json` | Carried forward from Role 08 V02 as fictional, unassigned templates. Kept outside runtime `assets/` because approved circuit briefs and canonical assignments are absent. | V02 source ledger states no real circuit was traced or intentionally reused. This is not a human similarity review; do not use as canonical map content until reviewed and approved. |
| Menu/race loops and four new SFX | `assets/audio/music/*.ogg`; `assets/audio/sfx/error-soft.ogg`, `finish-chime.ogg`, `neutralisation-alert.ogg`, `pit-stop-confirm.ogg` | Generated for V03 by custom deterministic synthesis code: oscillators, envelopes, and synthesized noise; no recording, voice, or third-party sample was used. | No external music or SFX license/attribution identified. Human listening and mix approval remain pending. |
| Three carried-forward SFX | `assets/audio/sfx/ui-confirm.ogg`, `race-radio-ping.ogg`, `decision-attention.ogg` | Procedurally synthesized for the Role 08 V02 package and carried forward unchanged. | V02 provenance ledger identifies original procedural synthesis with no recording, voice, or sample source. |
| Space Grotesk font | `assets/fonts/space-grotesk-latin-variable.woff2`, `assets/fonts/space-grotesk-OFL.txt`, `assets/fonts/space-grotesk.css` | WOFF2 and full license carried forward from V02; local face helper retained for self-hosting. Used to generate the static cover wordmark outlines. | **Copyright 2020 The Space Grotesk Project Authors. SIL Open Font License 1.1.** Keep the full OFL file alongside redistributed font files. Do not sell the font by itself or relicense it. |
| Atkinson Hyperlegible Next font | `assets/fonts/atkinson-hyperlegible-next-latin-variable.woff2`, `assets/fonts/atkinson-hyperlegible-next-OFL.txt`, `assets/fonts/atkinson-hyperlegible-next.css` | Latin-subset variable WOFF2 and full license sourced from the official Google Fonts repository; local CSS helper authored for V03. | **Copyright 2020–2024 The Atkinson Hyperlegible Next Project Authors. SIL Open Font License 1.1.** Keep the full OFL file alongside redistributed font files. Do not sell the font by itself or relicense it. Browser loading is not yet verified. |
| CSS helpers and package notes | `assets/fonts/*.css`, `assets/README.md` | Small original integration files authored for this project. They reference local assets with relative URLs. | No third-party code intentionally copied; font binaries remain separately licensed as listed above. |

## 2. Font source references

### Space Grotesk

- Official Google Fonts directory: <https://github.com/google/fonts/tree/main/ofl/spacegrotesk>
- Official OFL text: <https://raw.githubusercontent.com/google/fonts/main/ofl/spacegrotesk/OFL.txt>
- Official variable source used to outline the cover title: <https://raw.githubusercontent.com/google/fonts/main/ofl/spacegrotesk/SpaceGrotesk%5Bwght%5D.ttf>
- Google Fonts CSS reference: <https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300..700&display=swap>
- WOFF2 URL recorded in the V02 provenance ledger: <https://fonts.gstatic.com/s/spacegrotesk/v22/V8mDoQDjQSkFtoMM3T6r8E7mPbF4Cw.woff2>

### Atkinson Hyperlegible Next

- Official Google Fonts directory: <https://github.com/google/fonts/tree/main/ofl/atkinsonhyperlegiblenext>
- Official OFL text: <https://raw.githubusercontent.com/google/fonts/main/ofl/atkinsonhyperlegiblenext/OFL.txt>
- Official metadata records the variable `wght` axis from 200 to 800.
- Google Fonts CSS reference: <https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible+Next:wght@200..800&display=swap>
- WOFF2 source URL used for this candidate: <https://fonts.gstatic.com/s/atkinsonhyperlegiblenext/v7/NaPNcYPdHfdVxJw0IfIP0lvYFqijb-UxCtm5_wdGseiJn3o.woff2>

Both fonts are self-hosted in this payload; the CSS has no runtime external font request. Retain the system fallback, and test language coverage and the local variable face in the real app/browser before release.

## 3. Asset and AI provenance boundary

The V02 source ledger describes the carried-forward vectors and short cues as original project assets. The V03 workbench treated them as Role 08 authored material, not as third-party art. V03 cover rebranding, status icons, and new audio were produced through AI-assisted deterministic code/asset workflows, not through a separate image-generation, music-generation, or voice-generation service in this turn. The per-file AI-method and review-status fields are in `ASSET_LEVEL_PROVENANCE.csv` and explained in `AI_PROVENANCE_V03.md`.

No exhaustive external identity scan, human similarity review, or rights-owner sign-off is recorded here. The fictional names, sponsor placeholders, title, and artwork are not guaranteed exclusive or free of third-party claims. The owner’s title decision is not trademark clearance.

## 4. Required preservation and release checks

1. Keep both font OFL files with the corresponding WOFF2 files in any redistributed copy.
2. Keep all ten map templates out of runtime assets until approved fictional briefs, a canonical Role 09 mapping, and a human originality/content review are recorded.
3. Keep sponsor symbols anonymous; do not treat them as approved sponsor identities. Keep driver portraits fictional and do not infer names, nationality, flags, or real-person likenesses.
4. Keep essential gameplay/UI information in visible text. Audio is optional feedback, not a required signal.
5. Recheck CrazyGames cover/media guidance at submission time. No gameplay preview video, portal review, or publication is included here.
6. Update the per-file ledger and hashes whenever any asset is revised or replaced.
