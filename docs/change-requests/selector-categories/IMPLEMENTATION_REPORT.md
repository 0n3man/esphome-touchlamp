# Implementation report — Home Assistant selector categories

- Release version `simple-detector-1.2.11-selector-categories`
- Firmware source commit `1e9f5bdb6f8609bf926de3b463d33a4e5bc912f1`
- Previous firmware release `simple-detector-1.2.10-entity-categories`
- Shared package SHA-256 `1421d41f4c951401480ebcf01c06180756c5eaabcdb2f1818d776418ed434f0e`

## Changes implemented

**Touch Test - Stepped OFF Rise** and **Touch Test - Original Engine** now have the Home Assistant Configuration category. Only their category metadata changed. Both names, IDs, restore modes and detection behavior stay as in 1.2.10. All four production lamp files match 1.2.10. The production and regression reference packages match.

## Deviations from the requested design

None.

## Verification

The baseline check confirmed both switches had the Diagnostic category. The candidate category check passed for all four lamp definitions, covering the two changed entries and the seven previously checked entries.

- The full wrapper exited 0 with all 570 checks across 19 suites and the expected Comp persistence skip.
- ESPHome 2026.8.1 configuration and compilation exited 0 for all four lamps. All nine checked categories matched in each merged configuration. Exact commands, exit codes, output, and source hashes ship in the ZIP.

## Remaining limitations

The Home Assistant device page was not tested against a physical lamp. No firmware was installed or pushed.

## Recommended physical tests

After an authorized installation, verify the two switches appear in Configuration and retain their previous states. Verify that Waveform Capture remains in Diagnostics. The included protocol lists the exact checks. Starting from 1.2.10, only the shared package needs replacement.
