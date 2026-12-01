# Implementation report — simple-detector-1.0.0

| Release detail | Value |
|---|---|
| Release version | `simple-detector-1.0.0` |
| Experimental branch | `codex/simple-touch-engine` |
| Source revision | `31f3526ddee1461e73ca3db87bffb8cdfdb53c6b` |
| Previous verified release | Waveform 1.0.0, `d293d05aea1e8eb17bdb4f270ab6bd0f511f9846`, retained on `calibration-correction` |
| Shared YAML SHA-256 | `212478791c01dac2bc5b8276cdbf09839048058f599a61271a61f8f490d0bbc9` |

## Implemented changes

- **Touch Test - Simple Detector** selects the experimental control path. It boots OFF. The verified engine remains available immediately via the same switch. The experimental path uses the existing lamp action scripts, touch disable, OFF power-on inhibit and double-tap setting. Lamp YAMLs, BLE settings and relay scripts match the prior release.
- A known relay change abandons the candidate and clears the local sample history. The detector waits through a 350 ms guard and then gathers a short local window. It estimates the median and percentile spread from recent values. Agreement with a saved per-level baseline is unnecessary for experimental readiness.
- The departure must be large compared with the local spread and configured peak minimum, have either sign and exceed the minimum edge rate. The detector freezes the local origin for the excursion. It remembers a falling edge when the signal gives back at least 35% of peak and moves sharply toward the origin. Rebound cancels the tentative edge. Returning close to the origin for 250 ms confirms release. A gradual return can still qualify using the time it enters the return band. Comparison of changed readings uses an inferred interval bounded to 50–350 ms.
- The detector uses the existing short, long, and overlong duration boundaries. It bounds a candidate without a credible return at 9 s before collecting a new local window. The existing engine's calibration and persistence remain on the original path. Experimental outcomes are available in INFO logs tagged `touch_simple`. The waveform sampler and original state/reference diagnostics continue to show the original engine's state.

## Deviations and limitations

This is a selectable experimental build. The verified engine still owns gestures at boot. When the switch is on, the simple detector owns gesture classification and dispatch. The verified engine keeps servicing background calibration and telemetry, with its gesture actions gated out. No new calibration persistence writes were introduced.

In the BS replay, one very quick tap accepted by the existing firmware was below the alternative minimum. Another unlabelled overlong rejection from the existing firmware would dispatch a long in the experimental path. Two near-cutoff long classifications explicitly accepted by the user were preserved. Captures use repeated and sometimes sparse sensor readings. The replay supplies the original relay states and cannot model how different dispatches would affect later input. It does not establish false-trigger rates, physical thresholds, latency or fleet-wide accuracy.

## Regression and ESPHome verification

- The serial wrapper exited 0 with 355 original tests passing and the expected Comp persistence skip. All 13 ECR-001, 15 first-visit, and five waveform tests also passed.
- The experimental runner passed 48 synthetic checks across four configurations and 10 assertions on labeled BS clips. It replayed 31 complete clips with the actual candidate detector, and excluded one partial carry-over clip. The candidate ignored all four tested HA-only transitions, classified 09:03 as short, picked up both 09:01 longs and rejected both overlongs in the 08:59 clip.
- Commands, exit codes, hashes, original suite logs and replay outcomes are retained in `regression/simple-results/` and `regression/fresh-results/20261129T181626Z-4wNYF9/`.

- ESPHome 2026.8.1 configuration and compilation exited 0 on all four lamps using dummy credentials. The existing build-flags deprecation was the only warning. The candidate diff applied to a fresh extraction of the preceding ZIP and reproduced all tested source files.

## Recommended physical tests

Use the included `PHYSICAL_TEST_PROTOCOL.md`. Begin with BS, verify hands-off HA changes, then try short and long gestures and deliberate five-count holds. Repeat after relay changes. Save misses and unexpected actions. Record the actual short/double-tap settings. Repeat on MS after checking the first BS log. No firmware was deployed.
