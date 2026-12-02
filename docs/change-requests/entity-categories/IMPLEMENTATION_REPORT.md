# Implementation report — Home Assistant entity categories

- Release version `simple-detector-1.2.10-entity-categories`
- Firmware source commit `5d97aab8bfdc9a1002f0f578cb8453757e3f95e2`
- Previous firmware release `simple-detector-1.2.9-engine-isolation`
- Shared package SHA-256 `625bcbd125039ff07004ee53e5202c03b306aff71fd8443f414aee0942a94763`

## Implemented changes

Calibration Experiment Diagnostics, Dump Touch History, Touch Diagnostic Trace, and Touch Test - Hand Contact are marked as diagnostic entities. Touch Double Tap Required To Turn On and Touch Power ON Enabled are marked as configuration entities in the shared package. Each lamp's local touch disabled switch is also marked as a configuration entity.

Names, entity IDs, switch restore modes, actions, relay scripts, and detection logic stay as in 1.2.9. The four production lamp YAMLs change only on the category line for touch disabled. The shared package and each production YAML exactly match their regression references.

## Deviations from the requested design

None.

## Verification

The baseline check confirmed that the seven requested entities lacked category metadata. The targeted check passed for all four lamp definitions on the candidate. Incremental review confirmed the only firmware config changes are the requested category additions.

- `./run_regression.sh --full` exited 0 with all 570 checks across 19 suites, including the 355 baseline checks and 215 supplemental checks. The expected Comp persistence skip remains.
- ESPHome 2026.8.1 configuration and compile both exited 0 for BS, MS, Master and Comp. Confirmed all seven values in each expanded ESPHome configuration. Staged input hashes matched production sources.
- The release ZIP includes the exact tested YAMLs, incremental diff, and verification commands, outputs, hashes, and exit codes.

## Remaining limitations

The category changes were checked in ESPHome configuration and builds. The Home Assistant device page was not tested against a physical lamp. No device was deployed.

## Recommended physical tests

After installation, open the Home Assistant device page and verify the Configuration and Diagnostics lists. Verify existing automations still reference the same entities. Use the included protocol. Compile each lamp with its updated lamp-specific YAML as well as the shared package so its local Touch Disable category is included.
