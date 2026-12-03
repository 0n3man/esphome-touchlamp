# Implementation report — Guided touch evidence

- Release version `simple-detector-1.2.14-guided-touch`
- Firmware source commit `5eddaa6c090c31f6b350364936c98c17ff316e7e`
- Previous firmware release `simple-detector-1.2.13-wifi-signal`
- Shared package SHA-256 `1d92b784704b4e60cb5c01bbc57e378bee5ad1c52e5a2e5711b6a28a77305344`

## Changes implemented

Added threshold-crossing diagnostics to the Simple Engine's existing `RESULT` line. The record retains its final peak and configured minimum and adds the detection path, signed first and crossing offsets from the local reference, effective gate, signed change since the preceding distinct reading, and crossing time. A direct onset uses the same first and crossing sample. A stepped onset retains the first and confirming samples separately and preserves first-edge gesture timing.

Added a diagnostic session switch and three buttons for starting a cycle, explicitly marking the next touch, and labeling a miss. Three-level cycles are short, long at each level, then short. Comp uses short, long, short. The tester's marks are recorded alongside actual relay state, the configured slider, and any matching detector outcome. Misses snapshot up to 80 recent samples and drain at most four samples per tick. Unmarked sharp-edge summaries provide background evidence during a session. Outside a session, this observer emits no edge logs.

The existing detector continues to dispatch lamp actions normally. There are no automatic threshold adjustments. All four lamp-specific YAMLs match 1.2.13.

## Deviations from the requested design

This is the evidence-collection phase of the agreed approach. Quiet windows are selected from Home Assistant timestamps during offline analysis. The firmware does not assume an unmarked excursion is noise or calculate new guided recommendations. Its existing read-only adviser remains active.

## Verification

The baseline reproduced the missing crossing fields and absence of guided controls. Six targeted native cases passed for direct and stepped crossings, missed-waveform retention and timeout, session background logging and stop, and guided cycles for Master and Comp.

- The first full run exposed an OFF gate test assumption about the log-capture helper's generated source. The OFF gate and persistence fixtures now use the shared test logger directly, with the behavioral assertions preserved. The focused rerun passed. The optional capture change leaves ordinary native extraction byte-identical.
- The full wrapper exited 0 with all 576 checks across 20 suites and the expected Comp persistence skip. The ZIP includes commands, output, exit codes, and hashes.
- All four lamp configurations and builds passed under ESPHome 2026.8.1. Expanded configurations verified all four diagnostic controls and that the session defaults off. The staged source hashes match the release.

## Remaining limitations

An explicit attempt marker identifies the user's intent. The firmware cannot independently prove contact or decide whether every unmarked edge was noise. Edge summaries provide overnight screening, while full waveform captures or missed-touch buffers provide the raw evidence for replay. A session resets on reboot. Physical use was not tested and no lamp was deployed.

## Recommended physical tests

Keep the current settings and use the included protocol, starting with one lamp. Collect roughly ten labeled cycles and two quiet overnight windows before comparing thresholds. Check the controls in Home Assistant and confirm both successful and missed attempts can be located in the saved log.
