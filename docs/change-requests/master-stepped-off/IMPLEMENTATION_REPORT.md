# Implementation report — simple-detector-1.2.0-master-trial

| Release detail | Value |
|---|---|
| Version | `simple-detector-1.2.0-master-trial` |
| Branch | `codex/simple-touch-engine` |
| Source revision | `7f91d0b10c3ba1a5a53f81d434090c0ec4518e7a` |
| Previous verified release | `simple-detector-1.1.0`, commit `8d342c0814a31b88eac5102a6b3c1a1610c3a1a8` |
| Shared YAML SHA-256 | `4ed02325ee09ba098c4dc5df64d082c2379f92706502937d5f8a880007f99ace` |

## Changes implemented

Added **Touch Test - Stepped OFF Rise**, an opt-in diagnostic switch that resets to OFF at boot. Only the simple detector's OFF-state onset can use the trial rule. A sharp subthreshold step at least half the existing gate can hold its local origin for one additional distinct raw update, up to 350 ms. The next update must independently meet the slope requirement, continue the same direction and clear the original amplitude gate. Duration starts at confirmation. The previous release comparison path remains available by turning the trial switch off. Relay changes, touch disable and the OFF-state power inhibit prevent the trial from confirming an old edge. A `STEPPED_OFF` event identifies each confirmation.

## Deviations

The variant is enabled by a switch on Master for the pilot. The shared package exposes that switch on all four configurations, with the feature dormant by default. No production YAML edits, network or BLE changes, threshold reductions, changes to ON-state detection, new persistence writes or firmware deployment were made.

## Verification

The shipping implementation passed 73 targeted checks: one default-mode check, 16 synthetic checks, a labeled Master replay comparison and 55 unchanged BS replay comparisons. The latter include eight HA-only relay controls. Six complete Master clips were replayed. At a 90-count OFF threshold, the main Master problem clip produced two short actions with the switch OFF and four with it ON. A second Master clip still returned a long decision. The first run of the new fixture failed during Python parsing because an escape sequence was malformed. The harness was corrected and the original expectations passed. The failed fixture output is retained with the results.

The serial wrapper passed all 355 original checks with the existing Comp persistence skip. All 59 previous simple-detector, 13 ECR-001, 15 first-visit, and five waveform checks passed. ESPHome 2026.8.1 configuration and compilation exited 0 on all four lamps with dummy credentials. The only warning was the existing build-flags deprecation. Commands, outputs and hashes are included under `regression/stepped-off-results/` and the current wrapper results directory.

## Remaining limitations

The field inputs use approximately 250–300 ms between fresh raw readings. Offline replay follows recorded relay states and cannot simulate the consequences of issuing a different relay command. The earlier threshold sweep recovered the first waveform through 110 counts but failed at 120. The trial does not establish false trigger rates or fix Master Wi-Fi or BLE behavior. The actual device was not flashed or tested.

## Recommended physical tests

Apply the build to Master, leave the original-engine switch OFF and compare ordinary OFF taps with the new trial switch OFF and ON. Keep peak, double-tap and network settings fixed. Record hands-off HA relay changes and a hands-off OFF clip to watch for false power-on. The included protocol explains the test sequence and which logs to save.
