# Implementation report — Peak recommendation progress

- Release version `simple-detector-1.2.15-advisory-progress`
- Firmware source commit `7001907cad7fdf61c5f753eeff7c0580d5c6e4a5`
- Previous firmware release `simple-detector-1.2.14-guided-touch`
- Shared package SHA-256 `b18ed206c69d1005fa8c282e71d79a5815eb6ec0d53eab95f9e8ea976edcd8a4`

## Changes implemented

Added **Touch Peak Advice Rejected Samples**, an internal ESPHome web text sensor. It displays OFF and each ON level as progress toward five qualifying rejected observations. Comp shows one ON level. Counts are capped at 5/5 in the display, update as the existing Simple Engine adviser records samples, and refresh on the web page every five seconds. When Original is selected, the sensor reports that Simple is inactive.

The README now covers starting settings, small manual adjustments, running guided sessions, interpreting advisory progress, and trying a recommendation. The sensor is read-only. No thresholds, gesture logic, advisory decision criteria, or lamp-specific YAML files changed.

## Deviations from the requested design

None. The sensor displays rejected-sample progress. The existing diagnostics still give the exact accepted and rejected counts.

## Verification

The baseline check confirmed that rejected counts were available in trace logs without a web progress sensor. Seven targeted native cases passed. These cover successful recommendations, missing accepted or rejected data, insufficient duration, overlapping peaks, and the single-level display. The new missing-level-2 test preserves a valid OFF recommendation while ON remains unavailable and the display shows L2 0/5.

- The full native and static wrapper exited 0 with all 577 checks across 20 suites and the expected Comp persistence skip. The archive includes commands, output, exit codes, and hashes.
- All four ESPHome 2026.8.1 configurations and compilations exited 0. Expanded configuration checks verified the web-only diagnostic on all four configurations. Staged source hashes match the release inputs.

## Remaining limitations

The progress display counts qualifying rejected excursions. It cannot establish that an excursion was noise or predict when a quiet level will reach 5/5. A completed rejected count can still leave the recommendation unavailable if accepted data or peak separation is insufficient. No physical lamp was deployed or tested.

## Recommended physical tests

Finish your existing recommendation trial before installing. Use the included protocol to check the web sensor and compare it with the exact counts in Touch Diagnostic Trace. Record the original slider values before trying a recommendation manually.
