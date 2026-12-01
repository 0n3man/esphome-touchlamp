# Touch lamp engineering instructions

Read HANDOFF.md, TASKS.md and STATUS.md before editing. Use the latest verified release as the baseline. The Simple Engine is the default and the primary target for current gesture work. Preserve the Original Engine as an opt-in fallback and check which engine owns a code path before editing.

- Patch the immediately preceding verified release; no rewrite or major refactor without explicit approval. Review the full incremental diff.
- Preserve every existing feature, lamp-specific substitution, relay script and integration. Keep all four production YAMLs unchanged unless explicitly approved. Preserve BLE proxy configuration as shipped; BS must not acquire BLE. Master's temporary local experiment is not fleet policy.
- Keep packages/touch_engine_adaptive.yaml stable in name. Version archives, not package names.
- Preserve every existing regression case and expectation. Reproduce reported failures before changing code; add targeted tests. Never weaken assertions to obtain passes.
- Verify production/reference equality; synchronize the exact candidate package into regression/reference/packages before testing. Do not use TOUCH_CANDIDATE for release verification. Run suites serially because they share generated files.
- Run all 355 baseline tests plus new targeted cases. One existing Comp persistence skip is expected. Record actual counts, commands, exit codes, output and hashes. Investigate failures; distinguish timeout, compiler failure and assertion failure. Use run_regression.sh for existing suites; run and retain new targeted tests separately.
- Preserve conservative calibration flash writes, paired offsets and eligibility; no new routine writes. Keep INFO diagnostics event-driven and verbose telemetry opt-in.
- Distinguish native simulation, static checks, ESPHome compilation and physical testing. Do not claim any unexecuted validation. Use local secrets only; never disclose or commit them. No OTA/deployment without approval.
- Maintain STATUS.md after each meaningful step with changed files, test evidence, unresolved issues and exact next command. Resume from checkpoint after interruptions. Ask for input only for concrete blockers; do not stop merely because a long command needs splitting.
- Deliver complete four-lamp release ZIP, standalone shared YAML, incremental diff, fresh results and known limitations only after required tests pass. Exclude generated binaries, secrets and temporary files. Do not overwrite the baseline archive or tag.
- Ship an `IMPLEMENTATION_REPORT.md` alongside each release and include the same report in the release ZIP. Record the version and exact source commit, implemented changes, deviations, regression and ESPHome results, remaining limitations, and recommended physical tests.
- Archive the implementation report and any physical test protocol under a release-specific directory in `docs/change-requests/` and update its index. Keep original files in the release bundle.
