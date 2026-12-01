# Implementation report — simple-detector-1.2.1-master-trial

| Release detail | Value |
|---|---|
| Version | `simple-detector-1.2.1-master-trial` |
| Branch | `codex/simple-touch-engine` |
| Source revision | `893ee9fbb2d8e9f152b3cbe4837edaab082a08b0` |
| Previous verified release | `simple-detector-1.2.0-master-trial`, commit `7f91d0b10c3ba1a5a53f81d434090c0ec4518e7a` |
| Shared YAML SHA-256 | `ec8eae5eeef4c174c5566e5cce82fcc47b26ce568de3dd675e0134b5afbd6861` |

## Implemented changes

The original engine's background persistence check evaluates whether calibration has changed before reporting the quiet OFF wait. **Calibration update pending - waiting for quiet OFF signal** now means a meaningful, otherwise eligible update is blocked by the existing 20-count quiet check. When there is no meaningful difference, the web status shows **No meaningful calibration change** without an INFO status line for that outcome.

## Deviations

None. This is a status-only patch. The same predicates gate snapshot writes, including OFF stability, idle and hand state, quietness, anchor compatibility and routine-update eligibility. The comparison can now run before the quiet gate so the status can describe the actual blocker. Both touch detectors, the Master trial, waveform capture, and all per-lamp YAMLs are unchanged.

## Verification

Before the change, native fixtures with unchanged calibration and with a pending initial snapshot both displayed the identical quiet-signal wait. With the change, the unchanged fixture displays the no-change web status with no status INFO message. The pending fixture identifies the quiet blocker, then queues exactly one initial snapshot once the signal returns to quiet. The fixture checks both snapshot counters and the saved OFF reference.

All 522 checks passed, including 355 original checks with the expected Comp skip, 165 existing targeted checks, and two new status checks. ESPHome 2026.8.1 configuration and compilation exited 0 on all four lamps using dummy credentials. The existing build-flags deprecation was the only warning. The ZIP includes commands, hashes and outputs.

## Remaining limitations

The web status describes the most recent persistence check. The INFO log reports status transitions subject to its existing one-minute limit. The original background persistence code still runs alongside the simple detector. The log does not indicate whether a touch was detected. Actual flash timing and physical device behavior were not tested. No firmware was deployed.

## Recommended physical checks

During ordinary use, inspect the persistence status after a lamp has been OFF for at least ten minutes. The no-change case should stay visible on the web page without adding a persistence status line to the device log. The Master trial protocol from 1.2.0 still applies. There is no new touch behavior to exercise for this patch.
