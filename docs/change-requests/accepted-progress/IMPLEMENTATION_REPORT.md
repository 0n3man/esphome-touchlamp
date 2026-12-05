# Implementation report — Accepted peak sample progress

- Release version `simple-detector-1.2.16-accepted-progress`
- Firmware source commit `ed11434a36f4d52dc38affdf64ae25fa4a7f05c0`
- Previous firmware release `simple-detector-1.2.15-advisory-progress`
- Shared package SHA-256 `025ed7d5807572b71cbb987955ea862cc9a858156469169ef6040cc83cea4d08`

## Changes implemented

Added **Touch Peak Advice Accepted Samples**, an internal ESPHome web text sensor that displays each Simple Engine advisory state's progress toward 20 accepted observations. Comp displays OFF and its single ON level. Both progress sensors use the same formatting, update their cached text when a count advances toward its target and refresh the web display every five seconds. The rejected target stays five. Both show inactive when Original is selected.

The display uses the existing accepted observations without changing eligibility, thresholds, recommendation logic, or lamp-specific YAMLs. The README now explains both counts. BS results reported by the user were OFF 95 and ON 78. The user lowered OFF from 120 to 95 and left ON at 80 to test the OFF recommendation.

## Deviations from the requested design

None.

## Verification

The 1.2.15 baseline reproduced the missing accepted display. All seven targeted advisory cases passed. The new assertions cover initial counts, the completed count on both lamp types, and the explicit per-level `L3 19/20` case. Existing recommendation and rejection assertions remain in place.

`./run_regression.sh --full` exited 0 with 577 checks passing across 20 suites and the expected Comp single-level persistence skip. The production and regression-reference packages matched byte for byte. All four production YAMLs matched their references and the previous release.

ESPHome 2026.8.1 `config` and `compile` both exited 0 for BS, MS, Master, and Comp. Expanded configuration checks confirmed that both diagnostic text sensors are internal, included in the web interface, and set to refresh every five seconds. The release archive includes commands, output, exit codes, and source hashes under `regression/accepted-progress-results/` plus the full per-suite results.

## Remaining limitations

The counters show collection targets. A full counter alone cannot confirm that the observed touch and noise amplitudes provide a usable threshold. Advisory history is stored in RAM and clears on reboot. Physical testing was outside this verification and no firmware was deployed.

## Recommended physical tests

Complete the current BS trial at OFF 95 and ON 80 before installing. On a subsequent installation, confirm that ordinary touches advance the correct state in the accepted display and quiet observations advance the separate rejected display. Check all installed levels, including the single ON state on Comp. See the accompanying physical test protocol.
