# Implementation report — Master Arduino trial

- Release version `simple-detector-1.2.6-master-trial`
- Release source commit `8eee0e39d5a961e8a4b419bbfe375b73956bd747`
- Firmware configuration commit `2667c15c7c68891b478d88c9d2956b9250fd9d4e`
- Baseline version `simple-detector-1.2.5-master-trial`, commit `5c2026ffaaf713de9b49ca637794b1c4f3969602`
- Master YAML SHA-256 `7314db2d544232d22724018ab3b613f6a47effaa73589caba91beb48f1d5c088`
- Shared package SHA-256 `fc0473ffce1788d19a9b7f7dcf273ffcbc750e6e18a8937a042ce94bf6ffbb6f`

## Changes implemented

Master now uses the Arduino framework for its ESP32-S3 build. The configured short/long boundary is 1,000 ms, matching BS and MS. With Double Tap off, the simple detector classifies an otherwise valid 1,000 ms gesture as long. The Double Tap setting continues to use its existing special timing.

The Master trial removes its active BLE scanner and Bluetooth proxy configuration. Master retains its board, GPIO assignments, touch measurement duration, raw scale, relay behavior, Wi-Fi and Home Assistant configuration. The shared package and the other three production configurations match the baseline byte for byte.

## Deviations from the requested design

None. BLE is disabled on Master for this trial as requested.

## Verification

The pre-change native fixture reproduced the reported near-boundary behavior. At OFF and level 2, 950, 1,000 and 1,050 ms all classified as short, and 1,100 and 1,250 ms classified as long. The candidate preserved the 950 ms short result and classified 1,000 ms and each longer fixture as long on both levels. The baseline and candidate each passed 10 fixtures. These native tests exercise the shipping gesture lambda and do not measure physical sensor behavior.

In the preceding Master field run, the positive accepted OFF gestures had peaks from 92.0 to 170.1, with a median of 120.5 across 16 logged actions. The 14 positive accepted level-2 gestures ranged from 266.4 to 323.3, with a median of 311.5. These action-conditioned figures describe the comparison log and exclude missed gestures. Compare matched waveforms by relay state and include missed attempts before judging any amplitude change.

- The serial wrapper exited 0 with all 355 original native/static checks and the expected Comp persistence skip.
- Supplemental checks passed for the cutoff (10), OFF follow-through (8), OFF gate diagnostics (2), persistence status (2), historical stepped field replay (74), simple detector and field replay (59), waveform diagnostics (5), reference correction (13), and first visit (15).
- The first historical stepped field replay hit its all-short assertion at the new cutoff. Two gestures moved from short to long. The final replay explicitly verifies the new action sequences and preserves the original assertion in a second run at 1,100 ms. Both results are included.
- ESPHome 2026.8.1 configuration and compilation exited 0 for all four lamps. Master validated with Arduino and without BLE tracker or proxy entries. All builds reported the pre-existing build-flags deprecation. Staged source hashes matched the release sources.
- Commands, output, exit codes, staged source hashes, and the fresh wrapper summary ship in the ZIP.

## Remaining limitations

Raw amplitude, gesture reliability, and preference restore across the framework change require a physical Master test. No device was deployed. Arduino and disabling BLE occur together, so a change in readings cannot be attributed to either individually from this trial alone.

## Recommended physical tests

Use the included protocol to compare before and after waveforms at the same touch location, relay state, and sensitivity settings. Include OFF turn-ons after idle, near-boundary holds, and HA changes with no hand contact. Check Master's live settings after installation and verify it still responds to Home Assistant as expected.
