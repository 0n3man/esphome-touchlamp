# Implementation report — Master first-edge timing trial

- Release version `simple-detector-1.2.7-master-trial`
- Source commit `7b2aa908a173fd6a592a67293afa15abe52648c1`
- Baseline version `simple-detector-1.2.6-master-trial`, commit `8eee0e39d5a961e8a4b419bbfe375b73956bd747`
- Shared package SHA-256 `be0b6316caa20a8cacebc385d14220af2dcca6d10cb1ceb32f66988de3d0e887`

## Implemented change

Once a second reading confirms a stepped OFF touch, the simple detector uses the saved first sharp edge as the onset timestamp. The assignment now applies to both sharp and gradual confirming steps. Previously a second sharp step used the confirmation time, typically losing around 250 ms on Master. The second reading still has to pass the existing same-direction, time-window and amplitude checks.

The rule applies to any lamp using the simple detector with Stepped OFF Rise enabled. The switch retains its existing saved state and defaults off on first use. Direct detection, release confirmation, duration limits, relay behavior, and both engine selectors are unchanged. All four production configurations match 1.2.6, including Master's Arduino build, disabled BLE and 1,000 ms cutoff.

## Deviations from the requested design

None.

## Verification

Baseline and candidate both passed ten targeted native fixtures against their respective expected behavior. The candidate accepted a two-sharp-edge short touch that previously fell below the minimum. It classified a two-sharp-edge 1,100 ms hold as long where the preceding release measured 800 ms and called it short. A 250 ms total touch still failed the minimum. The tests also covered both signal polarities, below-threshold rises, reversals, expiry, inhibition and the disabled override.

The historical Master replay changes two short results to long with Stepped OFF Rise enabled at the current cutoff. The earlier action sequences remain asserted in separate replays with the corresponding historical timing and cutoffs. The initial assertion failure was retained in the evidence.

- The 11 latest Arduino Master waveform clips passed native replay comparisons with the previous timing. In a clip where Stepped OFF Rise was physically on, the new timing added one short action relative to the replay of the preceding build. The physical log already showed that action accepted at exactly 300 ms. Separate waveform sampling put the preceding replay just below the boundary. In a clip where the switch was physically off, the replay with the switch enabled showed one short-to-long change. With the switch off, all clips produced the same results under both versions.
- The original wrapper exited 0 with 355 checks and the expected Comp persistence skip. The supplemental suites passed for the Master cutoff (10), OFF diagnostics (2), persistence status (2), stepped historical and latest field checks (86 combined), simple detector including field checks (59), waveform diagnostics (5), reference correction (13) and first visit (15).
- ESPHome 2026.8.1 configuration and compilation exited 0 for all four lamp configurations. The pre-existing build-flags deprecation appeared. Staged source hashes matched the production sources.
- The ZIP includes command records, exit codes, logs, and the fresh wrapper summaries.

## Remaining limitations

The update applies to stepped OFF gestures only. It leaves direct and ON timing unchanged. Replay uses rounded raw readings and keeps the relay state from the captured run. It cannot establish how any altered action would affect later physical touches. No firmware was deployed or physically tested.

## Recommended physical tests

Use the included protocol for Master with Stepped OFF Rise on and the same thresholds as the previous trial. Compare counts of one and two for short turn-ons and counts of three and four for long touches while starting OFF. Test ON gestures separately and check HA transitions and unattended OFF operation.
