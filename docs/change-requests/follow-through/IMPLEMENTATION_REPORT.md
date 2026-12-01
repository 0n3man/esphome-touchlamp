# Implementation report — Master OFF follow-through trial

- Release version `simple-detector-1.2.5-master-trial`
- Firmware source commit `5c2026ffaaf713de9b49ca637794b1c4f3969602`
- Baseline version `simple-detector-1.2.4-master-trial`, commit `8da653ae1a7434d6ea2030a185d51d7101375e22`
- Shared package SHA-256 `fc0473ffce1788d19a9b7f7dcf273ffcbc750e6e18a8937a042ce94bf6ffbb6f`

## Changes implemented

With the simple engine and Stepped OFF Rise enabled, a sharp subthreshold first edge can be confirmed by the next distinct reading if it moves in the same direction, clears the effective gate saved at the first edge, and arrives within 350 ms. A newly admitted touch is timed from the first edge. A confirmation that already passed the old two-sharp-edge rule retains its original timing. The rest of the release and duration logic is preserved, including the 300 ms minimum with Double Tap off.

The shared package keeps the existing persistent Stepped OFF Rise switch. Its first-use default remains off. The trial targets Master. Any lamp with that switch enabled uses the updated rule. All four production configurations are byte-identical to the preceding release. The original engine, calibration persistence, and relay logic are unchanged.

## Deviations from the requested design

None. The trial uses the existing Stepped OFF Rise switch and does not lower the OFF amplitude gate.

## Field trace replay

The offline replay of rounded Master samples matched all eight recorded short turn-ons and recovered two of five likely missed attempts. With smaller second steps alone, the final missed attempt reached the amplitude gate but was rejected for duration. First-edge timing recovered it. No additional candidate was detected across 13 BS Home Assistant captures, including four transitions into OFF and 72.5 seconds of recorded OFF signal. The trial uses the recorded relay states in replay. A simulated actuation does not alter those inputs.

## Verification

- The serial `./run_regression.sh` run exited 0 with all 355 original checks and the expected Comp persistence skip. Seven suites met their original counts.
- The new native fixture passed all eight baseline reproduction cases and all eight candidate cases. The recorded candidate success covers both polarities. The fixtures also cover the original sharp-step timing, a below-gate second step, reversal, expiry, the disabled override, and power-on inhibition.
- The existing supplemental checks passed for the OFF gate diagnostic (2), persistence status (2), stepped OFF (73), simple engine with field fixtures (59), waveform diagnostics (5), reference correction (13), and first visit (15). The first supplemental stepped command used a BS-only waveform file as Master input. It reached the expected missing-capture assertion. The serial rerun with the established Master and BS sources passed. Both records are included.
- The compiled native replay used the baseline and candidate decisions with the same five Master clips, at OFF Peak 80. All ten per-capture expectations passed. The baseline produced 8 OFF short actions, with counts 0, 1, 1, 3, 3 by capture. The candidate produced 10, with counts 1, 1, 1, 3, 4. All the original OFF actions recurred at the same replay timestamps.
- ESPHome 2026.8.1 configuration and compilation exited 0 for BS, Comp, Master and MS. The existing build-flags deprecation warning appeared. Staged source hashes matched the shared package and all four production configurations.
- Commands, exit codes, output and source hashes are archived in `regression/follow-through-results/`, with the original suite results in `regression/fresh-results/20261130T151743Z-0jFsYO/`.

## Remaining limitations

Three likely early Master touches still fell below the gate. Master-specific false-trigger performance remains unknown. BS control captures cover about 73 seconds of OFF operation. The raw diagnostic samples are rounded and represent observed sensor cadence. Replay holds recorded relay states fixed. No physical installation or testing was performed.

## Recommended physical tests

Use the included physical test protocol on Master. Set OFF Minimum Peak to 80, enable Stepped OFF Rise, and leave Double Tap and the Original Engine override off. Try short turn-ons after idle and at different touch locations. Exercise short and long touches with the lamp on, test HA relay changes without touching the lamp, and check for unexpected turn-ons after a long OFF interval.
