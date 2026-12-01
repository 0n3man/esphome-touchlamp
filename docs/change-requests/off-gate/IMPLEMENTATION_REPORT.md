# Implementation report — simple-detector-1.2.4-master-trial

| Release detail | Value |
|---|---|
| Version | `simple-detector-1.2.4-master-trial` |
| Branch | `codex/simple-touch-engine` |
| Source revision | `8da653ae1a7434d6ea2030a185d51d7101375e22` |
| Previous verified release | `simple-detector-1.2.3-master-trial`, commit `a2c7346eb10dd152cb85d2d8d8318f0e836d3ab4` |
| Shared YAML SHA-256 | `82352815ec28f181e3eaa68b813c9001021ef2bf4722a0703ed233171a7c12dd` |

## Implemented changes

While the simple detector is active, waveform capture logs an `OFF_SETTINGS` line with the live OFF slider and stepped/double-tap settings. During the capture, `OFF_GATE` shows the live slider value, effective onset gate, displacement, raw step, slope decision, and accepted, pending or blocked result for available OFF readings. A stepped confirmation reports its original effective gate. The final `RESULT` includes the minimum captured at onset even outside waveform capture.

## Deviations

None. Existing onset, release and dispatch predicates are preserved. The OFF slider setting, persistence rules, original-engine interval, waveform sampling and all production YAMLs remain unchanged. Extra gate lines are limited to waveform capture.

## Verification

Two native diagnostic checks at an OFF slider of 120 confirmed identical action decisions with capture active and inactive. Both blocked a 110-count stepped rise and accepted a 160-count tap. The capture-on case logged the effective gate and both decisions. The capture-off case emitted no gate trace, and its final result still reported the captured minimum.

All 524 regression checks passed with the expected Comp persistence skip. ESPHome 2026.8.1 configuration and compilation exited 0 on all four lamps using dummy credentials. The existing build-flags deprecation was the only warning. Commands, outputs, checksums and the decoded lambda diff are in the release.

## Remaining limitations

This change reads the threshold from the device at test time. It cannot explain earlier observations without that telemetry. Logging may alter timing on a physical lamp. No physical test or deployment was performed.

## Recommended physical test

Follow the included Master OFF threshold protocol. Leave the current threshold untouched, capture a miss and a success if possible, and include the displayed slider value with the unfiltered device log. Compare it with the device's `OFF_SETTINGS`, `OFF_GATE` and `RESULT` lines.
