# Implementation report — Engine isolation trial

- Release version `simple-detector-1.2.9-engine-isolation`
- Firmware source commit `d5179d2148724228499f4d52ae12f64cd90584fa`
- Previous firmware release `simple-detector-1.2.8-master-trial`, source `8e477f49cd08f79b2202625edd5c03f4fa22dc75`
- Shared package SHA-256 `6617668b255c3b939c58b7580b3bd4dfb588c0b0e1334d45b87b920c878c752a`

## Implemented changes

Selecting Simple pauses the Original Engine's adaptive calibration, reference learning, gesture handling and calibration persistence. A small shared diagnostic path continues to collect loop timing, hand markers, experiment readings and history. The separate waveform capture continues in both modes. While Simple is active, its own recent sample reference and gesture state feed the shared displays. Its gesture thresholds, relay handling and advice rules are unchanged.

Selecting Original prepares a fresh live reference check. An unfinished gesture, pending tap, previous sampling window, and continuous persistence eligibility do not carry across time spent in Simple mode. Previously verified reference and offset data are retained for the existing verification paths. The selected engine alone dispatches lamp actions. All four production YAMLs and the persisted engine selector are unchanged.

## Deviations from requested design

None. The Original Engine remains available as a fallback. The adaptive manual recovery control now reports that it is inactive in Simple mode, where there is no adaptive calibration to recover.

## Verification

- The 1.2.8 native fixture reproduced `CALIBRATION_EXTENDED` with Simple selected. The candidate eliminated that event in the reproduced case, preserved shared timing and experiment telemetry, verified the live relay state in Original mode and returned to Simple without a phantom action.
- An initial targeted assertion exposed a stale relay number on entering Original calibration. The display now follows live relay observation. The prior engine-toggle fixture assumed adaptive calibration had already happened in the background. It now waits for live readiness and retains its original action assertions, including no actuation while switching.
- `./run_regression.sh --full` exited 0 with all 566 checks across 18 suites. That includes the original 355 and 211 supplemental checks, including three new isolation checks. The expected Comp persistence skip remains.
- ESPHome 2026.8.1 configuration and compilation exited 0 for BS, MS, Master and Comp. Staged source hashes matched the release inputs. The existing build-flags deprecation appeared.
- The ZIP carries the full regression wrapper with its fixtures, fresh commands and results, and the incremental firmware and native fixture patch.

## Remaining limitations

The simulation does not measure ESPHome scheduling on an installed lamp. The previous calibration log and lag coincided, but this verification does not establish the original cause of the lag or quantify its improvement. Native replay preserves captured relay changes. No lamp was deployed or physically tested.

## Recommended physical tests

Compare cumulative loop timing counters across similar periods, with and without waveform capture, while keeping saved thresholds and switches fixed. Exercise normal touches after idle and immediately after known Home Assistant relay changes. Verify both directions of engine switching hands-off and allow Original to verify its live reference. Use the included protocol for exact diagnostics.
