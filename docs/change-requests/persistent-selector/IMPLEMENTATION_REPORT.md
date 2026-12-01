# Implementation report — simple-detector-1.2.2-master-trial

| Release detail | Value |
|---|---|
| Version | `simple-detector-1.2.2-master-trial` |
| Branch | `codex/simple-touch-engine` |
| Source revision | `63a4d25270619310f26b5a868f555a422f7bef4b` |
| Previous verified release | `simple-detector-1.2.1-master-trial`, commit `893ee9fbb2d8e9f152b3cbe4837edaab082a08b0` |
| Shared YAML SHA-256 | `39af579abc6206eecd6ad1ae5b4d3d979057b6a9f03e5c5bb9581d945b1490ac` |

## Implemented change

**Touch Test - Original Engine** now uses ESPHome's `RESTORE_DEFAULT_OFF` policy. It restores its last saved state at startup. ON selects the original engine and OFF selects the simple engine. A lamp with no saved selection defaults to simple. The entity name and ID are unchanged. ESPHome's switch preferences store this selection separately from calibration records.

## Deviations

None. The selector restore policy is the only firmware change. Both touch algorithms, the stepped OFF trial policy, waveform capture, per-lamp YAMLs and calibration save gates are unchanged.

## Verification

Reviewed the installed ESPHome switch implementation, which loads the saved preference for persistent restore modes and uses the OFF default when no stored value exists. The native regression asserts the configured restore mode and exercises selecting each engine at runtime. A native test cannot certify a physical NVS write across power loss.

All 522 regression checks passed, with the expected Comp persistence skip. ESPHome 2026.8.1 configuration and compilation exited 0 on all four lamps with dummy credentials. The pre-existing build-flags deprecation was the only warning. Commands, output and hashes are included in the release.

## Remaining limitations

The previous firmware did not persist the selector. If no selection exists when installing this release, set the switch once to the desired state. ESPHome batches preference writes using its existing settings, so use a graceful restart to test immediately or allow the preference to flush before cutting power. No physical reboot or deployment was performed.

## Recommended physical test

Turn **Touch Test - Original Engine** ON and use a graceful ESPHome restart. Verify the switch remains ON. Turn it OFF, restart again, and verify it remains OFF. Confirm one ordinary gesture in each mode if practical. The separate stepped OFF trial still starts disabled after reboot.
