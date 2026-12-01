# Implementation report — simple-detector-1.1.0

| Release detail | Value |
|---|---|
| Release version | `simple-detector-1.1.0` |
| Branch | `codex/simple-touch-engine` |
| Source revision | `8d342c0814a31b88eac5102a6b3c1a1610c3a1a8` |
| Previous release | `simple-detector-1.0.0`, commit `31f3526ddee1461e73ca3db87bffb8cdfdb53c6b` |
| Shared YAML SHA-256 | `49e1970e73418d3b85dbbe207c6e11b3c0351c50e3f4330f35eefdedf7eb7302` |

## Implemented changes

The simple detector now controls gestures on boot. **Touch Test - Original Engine** starts OFF. Turning it ON selects the original detector. Turning it OFF returns control to the simple detector. The override is volatile and resets to OFF after reboot. The previous simple-enable switch is replaced by this new entity, so HA may display the old entity as unavailable after updating. Both detector algorithms, waveform output, lamp configurations, and physical relay scripts match the previous release.

## Deviations from the requested design

None. The original detector remains selectable at runtime, and the existing Git baseline branch `calibration-correction` remains at `d293d05`. The selector change leaves the earlier BS pilot's waveform and duration rules intact.

## Verification

Historical native suites explicitly exercise the original engine. The simple-detector suite starts from the production default, checks the selector's restore mode, and toggles original and back to simple with action assertions. All 59 checks in that suite passed, including 10 assertions on labeled BS waveform clips. Source comparison after normalizing the selector expression confirmed both algorithms are otherwise identical to the preceding release.

The complete serial regression run passed all 355 original checks with the expected Comp persistence skip, plus 13 ECR-001 checks, 15 first-visit checks, and five waveform checks. ESPHome 2026.8.1 configuration and compilation exited 0 on all four lamps using dummy credentials. The existing build-flags deprecation was the only warning. The release includes the outputs, commands, source hashes and exit codes.

## Remaining limitations

Previous timing findings still apply. In the BS pilot on 1.0.0, a 251 ms waveform tap fell below the configured 300 ms minimum, and an intended short registered 1.051 seconds. Selection changes leave those thresholds and edge estimates in place. The new boot default has not been physically tested with this release.

## Recommended physical tests

Start on BS after updating. Verify the original-engine switch is OFF after reboot and ordinary touches use the simple detector. With hands clear, turn the switch ON, test one ordinary tap using the original engine, then turn it OFF and repeat. On the next lamp, repeat hands-off HA changes and basic short/long checks before expanding use. Save waveform and text logs for unexpected actions. No firmware was deployed.
