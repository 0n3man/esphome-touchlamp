# Project status

- **Current firmware on main:** `simple-detector-1.2.13-wifi-signal`, source `e3dfadc4eb6f51e05a93e77f4d3d328b73c06300`. Git tag `v1.0.1` marks this release. Simple Engine is the default. The Original Engine remains an opt-in fallback.
- **Verified:** **570 native and static checks** across 19 suites, including 355 baseline checks and 215 supplemental checks, with one expected Comp persistence skip. ESPHome configuration and compilation passed for BS, MS, Master and Comp with ESPHome 2026.8.1. [Implementation report](docs/change-requests/wifi-signal/IMPLEMENTATION_REPORT.md).
- **Recovery after a VM rebuild:** clone `main`, follow [README.md](README.md), then activate the native virtual environment and run `./run_regression.sh --full`. Set up the separate ESPHome environment and use the dummy secrets template to validate and compile. Restore deployment credentials from your private backup for any later installation.
- **Next field work:** continue ordinary use on the Simple Engine. Capture annotated misses and observe the advisory fields. See [TASKS.md](TASKS.md).

## Reproducible full release regressions

- The original wrapper ran 355 baseline checks. The 1.2.8 release also ran 208 supplemental checks through separate commands. All runners are tracked.
- Added `./run_regression.sh --full` and five allowlisted waveform fixtures. The fixtures retain complete clips and their relative sample timing. The raw source logs include private IP addresses. The fixture export excludes them and all surrounding log metadata.
- Verified `./run_regression.sh --full`: all 563 checks passed across 17 suites, with the expected Comp persistence skip. Native field actions matched the 1.2.8 runs. Local results are under `regression/fresh-results/20261201T014832Z-LC7zgq/`. Firmware and the production tag are unchanged. Next regression run: `./run_regression.sh --full`.

- Release reports and physical test protocols are indexed under [Engineering changes](docs/change-requests/README.md). Historical records retain their original test counts.
- Verified the archive against the original release artifacts and checked all index links. `./run_regression.sh static` passed all 29 checks. The wrapper, fixtures, and firmware were unchanged.

## Engine isolation trial

- Baseline native fixture reproduced `CALIBRATION_EXTENDED` during Simple mode while passive diagnostics were active. Candidate stops adaptive processing after the shared diagnostic work and refreshes live references when Original is selected again. Simple supplies its own waveform reference/state and gesture counters.
- The first targeted run exposed a stale relay-number diagnostic during Original calibration. Updated the relay diagnostic on observation rather than waiting for idle. Three targeted checks then passed for Simple actuation and diagnostics, fresh Original verification, and switching back.
- Next: run `./run_regression.sh --full` in the native environment, and verify ESPHome configuration and compilation for all four lamps.

- Firmware source commit `d5179d2148724228499f4d52ae12f64cd90584fa`. Full native/static runner exited 0 with 566 checks across 18 suites and the expected Comp skip. The previous switch test now waits for live Original verification and retains its original gesture assertions.
- All four ESPHome configurations and compiles exited 0. Evidence is in `regression/engine-isolation-results/` and `regression/fresh-results/20261201T140851Z-5CYCpQ/`. The production 1.2.8 GitHub baseline stays in place while this trial is local.
- Next: package trial 1.2.9, verify release checksums, and use the [field protocol](docs/change-requests/engine-isolation/PHYSICAL_TEST_PROTOCOL.md) to compare physical lag.
- Trial 1.2.9 is packaged in `release/engine-isolation/`. All five checksums passed, all 1,217 ZIP entries verified, and the incremental patch reproduced all four changed firmware and native fixture source files against 1.2.8. Recheck with `cd release/engine-isolation && sha256sum -c SHA256SUMS`. The next step is the physical trial. Nothing was deployed or pushed.

## Offline Simple release timing experiment

- Replayed the 1.2.9 BS detector against 55 historical clips, four recent clips, and seven synthetic controls. Ran the current release rule, three proportional return bands and one guarded variant in an isolated native harness. No source, YAML, release artifact or deployment was changed.
- The guarded variant kept both recent result classifications and advanced the two delayed actions by 250 and 255 ms. The first comparison seeded the in-progress gesture from its firmware result because capture started after onset. Physical relay states were treated as recorded inputs. Replays cannot infer what an earlier physical relay action would do to later samples.
- All variants added an unverified short action in historical clip 2104681. No extra action appeared in the four isolated HA controls. The proportional versions cut a synthetic ongoing hold short. The guarded version avoided single-step dips but still cut a hold short when the signal dipped in two stages. Keep the current rule.
- Reproduce with `.venv/bin/python /tmp/touch-release-replay.cW0i8l/replay.py`. Exit 0. Results at `/tmp/touch-release-replay.cW0i8l/results.txt`.

## Home Assistant entity categories

- The 1.2.9 baseline fixture confirmed that all seven requested controls lacked category metadata on each of the four lamps.
- Scope is category metadata only. Next: add diagnostic/config categories, synchronize references, and verify all four effective configurations and full regression.

- Added four diagnostic categories and three configuration categories, including the lamp-local Touch Disable entries. Production and reference files are synchronized. Four targeted cases passed. The full suite now expects 570 checks. Next: run the full suite and compile each lamp.

- Source commit `5d97aab8bfdc9a1002f0f578cb8453757e3f95e2`. Full suite exited 0 with 570 checks across 19 suites and the expected Comp skip. All four ESPHome configs and compiles exited 0, and each expanded config had all seven expected categories. Evidence in `regression/entity-category-results/` and `regression/fresh-results/20261202T131534Z-WHvy1j/`. The category update and the prior isolation trial remain on the local development branch.
- Next: package and validate 1.2.10 via `python3 /tmp/package-entity-categories.py`, then verify the [Home Assistant groups](docs/change-requests/entity-categories/PHYSICAL_TEST_PROTOCOL.md) after a separately authorized installation.
- Packaged 1.2.10 and verified all five checksums and the incremental diff against 1.2.9. Recheck with `cd release/entity-categories && sha256sum -c SHA256SUMS`. No lamp was deployed and nothing was pushed.

## Home Assistant selector categories

- The 1.2.10 baseline publishes Stepped OFF Rise and Original Engine as diagnostics. Scope is to change those two categories to Configuration.
- Next: update the shared YAML and its reference, extend the category check, then run the full suite and ESPHome compile verification.

- Changed only the two shared switch category values. Production and reference package match. Targeted category validation passed on all four lamp definitions. Next: run `./run_regression.sh --full` and the four ESPHome builds.

- Source commit `1e9f5bdb6f8609bf926de3b463d33a4e5bc912f1`. All four ESPHome configs and compiles exited 0. The expanded configurations had the new categories and the same seven prior categories. The full regression wrapper is finishing. Next: check its final summary, archive the report and package 1.2.11.
- The full suite exited 0 with all 570 checks and the expected Comp skip. Evidence in `regression/selector-category-results/` and `regression/fresh-results/20261202T133447Z-Dd5NOE/`. Next: package with `python3 /tmp/package-selector-categories.py` and verify the checksums.
- Packaged 1.2.11 and verified all five checksums and the incremental diff against 1.2.10. Recheck with `cd release/selector-categories && sha256sum -c SHA256SUMS`. No lamp was deployed and nothing was pushed.

## Touch Power ON Enabled in Controls

- The 1.2.11 category fixture passed on all four lamps with Touch Power ON Enabled in Configuration. Scope is to remove its category so Home Assistant lists it in Controls.
- Next: synchronize the shared package, run the expanded-category check and verify all 570 native/static checks and four ESPHome builds.

- Removed the single category line and synchronized the reference. All four targeted checks passed. Source commit `b792787a1d671caa06da8a043dbb112980d3cfb2`. Reviewed the diff and verified lamp YAML equality with 1.2.11. Next: collect the full runner and ESPHome exits under `regression/power-control-results/`.
- Full suite exited 0 with 570 checks and the expected Comp skip. All four ESPHome configs and compiles exited 0, and each expanded config confirmed the expected controls. Evidence in `regression/power-control-results/` and `regression/fresh-results/20261202T134239Z-UA3Hsz/`. Next: package with `python3 /tmp/package-power-control.py`.
- Packaged 1.2.12 and verified all five checksums and the incremental diff against 1.2.11. Recheck with `cd release/power-control && sha256sum -c SHA256SUMS`. No lamp was deployed and nothing was pushed.

## Internal Wi-Fi signal diagnostic

- Verified no Wi-Fi RSSI sensor in the 1.2.12 baseline and that all four lamp web servers expose internal entities. Added a shared 30-second internal Wi-Fi Signal Strength sensor and synchronized the regression reference. Next: validate the merged configs, run the full regression suite, and build each lamp.

- Source commit `e3dfadc4eb6f51e05a93e77f4d3d328b73c06300`. Four targeted checks passed. BS expanded configuration shows an internal diagnostic sensor, dBm units, 30-second updates and internal web display enabled. The full wrapper and four ESPHome builds are running. Next: collect their exits in `regression/wifi-signal-results/`.

- The full regression wrapper exited 0 with 570 checks and the expected Comp skip. Results are in `regression/fresh-results/20261202T232506Z-tH0Ewy/`. BS and Comp ESPHome config/compile checks exited 0. Next: finish Master and MS, verify the merged RSSI definitions, and package 1.2.13.
- All four ESPHome config/compile runs exited 0 and all four merged configs passed the internal RSSI check. Evidence in `regression/wifi-signal-results/`. Next: package with `python3 /tmp/package-wifi-signal.py` and verify archive checksums.
- Packaged 1.2.13 and verified all five checksums and the incremental diff against 1.2.12. Recheck with `cd release/wifi-signal && sha256sum -c SHA256SUMS`. The next step is a physical web-interface check. No lamp was deployed.

## Guided touch evidence collection

- The 1.2.13 baseline reports the final peak and configured minimum but lacks the signed crossing offset and effective gate. It has no guided test controls. The baseline static reproduction passed.
- Next: add end-of-gesture crossing fields and the passive, explicitly marked session workflow. Keep detection and threshold recommendations unchanged.

- Implemented signed first and crossing deltas, actual gate, crossing sample time and step, and path in Simple results. Added the opt-in session, guided markers, explicitly marked misses with bounded four-second buffers, and unmarked edge evidence. Six targeted native cases passed on Master and Comp. The adviser and actual thresholds are unchanged.
- Next: `./run_regression.sh --full` and four-lamp ESPHome validation.

- The first full suite stopped at the OFF gate diagnostic's brittle assertion on the test logger source text. The shared test logger now captures that tag directly, so removed the obsolete textual rewrite while preserving its behavioral assertions. Both OFF gate checks and all six guided checks passed in a focused run. Next: rerun the full wrapper once with the fixed harness.
- The existing persistence log fixture contained the same source-text assumption. Moved its capture into the shared harness before that suite ran. Firmware was unchanged, and ordinary harness extraction omits this optional logging block.
- All four ESPHome configs and compiles exited 0, and all four expanded configs expose the guided diagnostic controls. Next: confirm the rerun summary.

- Verification complete. Source `5eddaa6c090c31f6b350364936c98c17ff316e7e`, supplemental test harness fixes through `b96e85d`. The final full wrapper exited 0 with all 576 checks and expected Comp skip. Results in `regression/fresh-results/20261203T141651Z-JDEh4y/`. Four builds and all four expanded checks passed. Next: run `python3 /tmp/package-guided-touch.py` and verify the archive.
- Packaged 1.2.14 and verified the archive, its five checksums and incremental diff against 1.2.13. Recheck with `cd release/guided-touch && sha256sum -c SHA256SUMS`. No lamp was deployed and nothing was pushed.

## Peak recommendation progress

- Verified that 1.2.14 exposes rejected counts only through the diagnostic trace. Requested change is a Simple Engine web-only display of progress toward five rejected observations per state, plus a README tuning and guided-session workflow.
- Next: add passive diagnostics and verify the existing recommendation results and the single-level Comp display.

- Added the internal rejected-sample progress text sensor and documented the tuning and guided-session steps. The adviser still uses the same observations and thresholds. Seven targeted checks passed, including a missing level-2 case and Comp's one-level display.
- Next: run the full wrapper and all four ESPHome builds, then verify the merged diagnostic settings.

- Source commit `7001907cad7fdf61c5f753eeff7c0580d5c6e4a5`. Full regression passed 577 checks with the expected Comp skip. All expanded ESPHome configurations confirmed the internal diagnostic. BS, Comp, and Master compiled. Next: check the MS compile exit, complete the report, and build the release archive.
- MS compile exited 0. All four ESPHome checks and builds passed. Evidence is under `regression/advisory-progress-results/`; the full wrapper output is in `regression/fresh-results/20261205T134433Z-KjID71/`. Next: package 1.2.15 with `python3 /tmp/package-advisory-progress.py` and verify its checksums.
- Packaged 1.2.15 and verified all five checksums and the incremental diff against 1.2.14. Recheck with `cd release/advisory-progress && sha256sum -c SHA256SUMS`. Nothing was deployed or pushed. Finish the existing advisory trial before installing so its RAM history is preserved until then.

## Peak accepted-sample progress

- BS field result reported both recommendations, OFF 95 and ON 78. User lowered the actual OFF slider from 120 to 95 and left ON at 80 for the comparison.
- Confirmed 1.2.15 displays rejected progress and lacks the matching accepted display. Next: add a web-only accepted progress display and verify existing advisory behavior.

- Added the matching internal accepted progress display, using the same per-level formatting and an accepted target of 20. The README explains both counters. All seven targeted advisory checks passed with the existing threshold results and new accepted-progress assertions. Next: full regression and four ESPHome builds.

- All four ESPHome config checks passed. Expanded config inspection confirmed both progress displays are internal and refresh every five seconds. BS, Comp, and Master compiled. MS compile and the tail of full regression are in progress. Next: check the final exits in `regression/accepted-progress-results` and package 1.2.16 after both pass.
- Verification complete for firmware commit `ed11434a36f4d52dc38affdf64ae25fa4a7f05c0`. All 577 full regression checks passed with the expected Comp skip. All four ESPHome configs and builds exited 0. Evidence is in `regression/accepted-progress-results/` and `regression/fresh-results/20261205T210839Z-NFpHen/`. Report and protocol are indexed under `docs/change-requests/accepted-progress/`. Next: run `python3 /tmp/package-accepted-progress.py` and verify the archive checksums.
- Packaged 1.2.16 and verified all five checksums and the incremental patch against 1.2.15. Recheck with `cd release/accepted-progress && sha256sum -c SHA256SUMS`. No deployment or push. Physical follow-up is the BS trial at OFF 95 and ON 80 and the protocol included in the release.

## Quiet-time peak advice

- Reproduced on 1.2.16 with the native Simple Engine: 20 accepted touches and over four simulated idle hours per state with zero rejects still yielded no OFF recommendation. Expected baseline failure retained under `regression/quiet-time-results/`. Next: implement per-state idle observation and run the targeted native checks.
- Added the quiet-time fallback and **Touch Peak Active Time Remaining**. Seven targeted checks passed, including mixed evidence, no credit for disabled time or missed scheduler ticks, cumulative visits, inadequate touch counts, noise overlap, refinement, and Comp. Full regression and all four ESPHome builds are running. Next: inspect the exits in `regression/quiet-time-results/` and verify the expanded ESPHome entity configuration.
- Source committed locally as `bf62d8393d52aa7fc79316e03852414f70f263f8`. Preserved unrelated local README edits and kept them outside the release commit. Added report and test protocol drafts. BS and Comp built successfully. Next: run the expanded sensor check after all configs are generated, then collect remaining results.
- Expanded configurations passed for all four lamps. Confirmed source, regression reference, and isolated build-stage packages match. Master compiled and MS is building. The full native wrapper has reached reference-correction replay. Next: verify both final exits and archive results.
- All 577 full regression checks passed with the expected Comp skip. All four ESPHome configs and compiles passed. Evidence is under `regression/quiet-time-results/` and `regression/fresh-results/20261206T182319Z-uZJ40R/`. Reports are indexed in `docs/change-requests/`. Next: run `python3 /tmp/package-quiet-time.py` and verify release checksums.
- Packaged and verified 1.2.17. All five checksums passed. The incremental patch reproduced all five source changes against the verified 1.2.16 archive. Recheck with `cd release/quiet-time && sha256sum -c SHA256SUMS`. No deployment or push. Physical follow-up is to monitor a zero-reject state through four measured idle hours and compare normal-use performance.

## GitHub v1.0.2

- GitHub `main` can fast-forward to the verified 1.2.17 source. The release docs identify the new tag and the README uses repository-relative links and copyable build and logging commands. Next: publish the branch and annotated tag atomically with `git push --atomic origin HEAD:refs/heads/main refs/tags/v1.0.2`, then compare the remote refs.
