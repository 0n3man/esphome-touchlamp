# Implementation report — simple-detector-1.2.3-master-trial

| Release detail | Value |
|---|---|
| Version | `simple-detector-1.2.3-master-trial` |
| Branch | `codex/simple-touch-engine` |
| Source revision | `a2c7346eb10dd152cb85d2d8d8318f0e836d3ab4` |
| Previous verified release | `simple-detector-1.2.2-master-trial`, commit `63a4d25270619310f26b5a868f555a422f7bef4b` |
| Shared YAML SHA-256 | `b0740951b5edfd7aeb227aa94aa4b91b793dea02eb71a7470cca3e45b38d9bbc` |

## Implemented change

**Touch Test - Stepped OFF Rise** now uses ESPHome's `RESTORE_DEFAULT_OFF` policy. It restores its last saved state across reboots and defaults to OFF when no setting is saved. The name and ID are unchanged. **Touch Test - Original Engine** remains persistent as in 1.2.2. Switch preferences are separate from calibration snapshots.

## Deviations

None. This is a one-setting firmware change. The stepped rise logic, detection thresholds, calibration save conditions, and four individual lamp YAMLs match 1.2.2.

## Verification

Native checks assert the restore policy and retain the previous stepped-rise and engine selection replay expectations. The compiled ESPHome sources use persistent restore with OFF as the first-use default for both switches.

All 522 regression checks passed, with the expected Comp persistence skip. ESPHome 2026.8.1 configuration and compilation exited 0 for all four lamps using dummy credentials. The pre-existing build-flags deprecation was the only warning. The release includes command outputs and the generated restore-mode settings.

## Remaining limitations

This firmware was not deployed or tested by rebooting a physical lamp. ESPHome batches preference writes using the existing settings. Use a graceful restart for an immediate check, or wait for the preferences to flush before disconnecting power.

## Recommended physical test

On Master, leave **Touch Test - Original Engine** OFF and turn **Touch Test - Stepped OFF Rise** ON. Use a graceful ESPHome restart and verify the switch remains ON. Turn it OFF and repeat the check. The included Master trial protocol still applies after checking the switch.
