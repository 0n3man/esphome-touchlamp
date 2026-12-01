# Implementation report — waveform-1.0.0

| Release detail | Value |
|---|---|
| Release version | `waveform-1.0.0` |
| Source revision | `d293d05aea1e8eb17bdb4f270ab6bd0f511f9846` |
| Previous verified release | `first-visit-1.0.0`, commit `5065b8070f71b5bfc10fd8e879a6854101c8ea38` |
| Shared package SHA-256 | `18f8c754c0676561467ad91d33edac6c1e9302744b9e06698fd6a26c2be5390e` |

## Changes implemented

Added **Touch Test - Waveform Capture**, an opt-in diagnostic switch that starts OFF on boot. A separate 50 ms observer logs the latest scaled raw reading, device uptime, capture ID and sample sequence, actual relay level, existing hand-marker state, engine reference and engine state. Start and end records delimit captures. Logging ends after 20 seconds or a manual stop, and the timeout turns the switch off. Capture state is RAM-only. The existing engine lambda and all four production lamp YAMLs match the previous release. The observer does not dispatch relay actions or update calibration.

## Deviations and limitations

The agreed pre-event observation is supplied by arming a capture before a maneuver. Capture is manual, with no pre-trigger buffer or automatic event-triggered capture. This keeps the data independent of whether the existing detector noticed the touch at all. Existing gesture and control logs provide engine decisions. Use the run sheet or external timing to label physical contact. The existing hand marker can influence calibration, so include marker-off repetitions in the relay-transition trials.

The observer and detector run on separate schedules. Samples carry actual device timestamps, and repeated raw readings can reflect the sensor's own update cadence. ESPHome may drop log lines, and enabled capture logging could influence timing. Sequence numbers and actual timestamps help find both effects. Physical timing, sensor update cadence, and log delivery remain unverified. No device was flashed or tested.

## Regression and ESPHome verification

The targeted native observer tests exercise no output while off, scaled raw/relay/marker fields and actual timestamps, manual stop, timeout and reset, and uptime wraparound.

- All five observer checks, all 355 original checks, all 13 ECR-001 checks, and all 15 first-visit checks passed. The existing Comp persistence skip was observed. Native results and exact commands are in `regression/waveform-results/` and `regression/fresh-results/20261129T132644Z-ryphCB/`.

- ESPHome 2026.8.1 configuration and compilation exited 0 for BS, MS, Master and Comp using dummy secrets. The existing `build_flags` deprecation was the only warning. The build logs, exact commands, exit codes and source hashes are in `regression/waveform-results/esphome/`.
- Applying the incremental diff to an extraction of the preceding release reproduced all three tested source files.

## Recommended physical tests

Start with BS and check the capture format before repeating on MS. Collect marked and independently timed settled touches, closely timed touches after HA relay transitions, relay transitions with hands off, and hands-off clips at a constant level. Save missed attempts alongside successful ones. The companion `PHYSICAL_TEST_PROTOCOL.md` specifies durations, repeats, and what to return.
