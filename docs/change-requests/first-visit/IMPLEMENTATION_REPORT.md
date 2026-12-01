# Implementation report — first-visit-1.0.0

| Release detail | Value |
|---|---|
| Release version | `first-visit-1.0.0` |
| Firmware and test source commit | `5065b8070f71b5bfc10fd8e879a6854101c8ea38` |
| Previous verified release | ECR-001, `3ec0cb1d0113821954a6e58cc21a43f2a3adf40b` |
| Shared YAML SHA-256 | `a9ccc8486a3ec22db5304c6ceba57d4cdb8b774d371ef9c2394a1fff432b660c` |

## Changes implemented

- At the existing 36-sample first ON calibration gate, the engine now calculates the median and percentile spread from the samples it already has. The prior code used the current filtered reading and a zero spread until 40 samples were available.
- The fast first-visit path now also requires the live raw reading to be within 35 counts of the median. A matching first visit reached readiness at 1.8 seconds in native simulation. A spike or wide window delays readiness until the existing calibration process accepts a suitable window.
- Added native calibration checks and a repeatable BS/MS gesture-timing sweep. Production lamp YAMLs are byte-identical to ECR-001. The shared package filename, gesture classification, and persistence rules were preserved.

## Deviations from the requested design

The calibration change follows the agreed design. Gesture timing work reached the measurement stage. Classification remains unchanged because the available field log lacks independently timed physical contact and release labels. The 96-case synthetic sweep was run on both versions and produced identical actions.

## Regression and ESPHome results

| Verification | Result |
|---|---|
| Pre-change native reproduction | Three expected failures reproduced on MS L2, plus one clean control |
| Original regressions | 355 passed, with the expected Comp persistence skip |
| ECR-001 regressions | 13 passed |
| First-visit regressions | 15 passed |
| Timing sweep | 96 cases per version, identical action results |
| ESPHome 2026.8.1 config and compile | Exit 0 for both operations on BS, MS, Master, and Comp |

The native reproductions confirmed that a single sample could move an otherwise stable MS L2 reference of 2120 to 2272 or 1968. The candidate rejected both spikes and the wide-window sequence. ESPHome used dummy credentials and the existing build cache. The existing `build_flags` configuration deprecation appeared on all four builds. The Comp pointer-comparison warning remained absent, and no new warning was observed.

Exact commands, exit codes, source hashes, and logs are included in the ZIP under `regression/first-visit-results/` and `regression/fresh-results/20261128T172447Z-KYNUYd/`.

## Remaining limitations

A stable, unmarked held contact can resemble a new baseline. The bounded first-visit fallback remains in place. The field log cannot establish what caused the original MS L2 reference of 2490.4. In the deliberately boundary-heavy synthetic sweep, 32 short inputs dispatched a long action and 16 long inputs dispatched a short action. These counts describe the fixtures and do not estimate field error rates. Physical behavior is unverified, and no firmware was deployed.

## Recommended physical tests

1. With separate approval, test BS first and then MS. Reboot or establish that a level is unseen, then visit L1, L2, and L3 with the electrode clear. Capture first-visit and revisit readiness, the reference accepted, and any unexpected change to the lamp.
2. Repeat the first-visit sequence with marked contact and controlled brief disturbances across the transition. Verify that the lamp settles to the expected reference after release and performs no unintended action.
3. Record independently timed contact onset and release, timestamped raw samples, relay changes, and firmware actions. Exercise weak and strong touches of both observed polarities immediately after a relay change and on a settled lamp. Include durations around one second to compare short and long classification.
4. Smoke-test Comp's single-level calibration and Master's double tap after the BS/MS checks. Keep Master's Wi-Fi/BLE experiments separate.
