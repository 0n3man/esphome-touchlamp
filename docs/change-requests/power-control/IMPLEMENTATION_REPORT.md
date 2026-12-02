# Implementation report — Touch Power ON Enabled in Controls

- Release version `simple-detector-1.2.12-power-control`
- Firmware source commit `b792787a1d671caa06da8a043dbb112980d3cfb2`
- Previous firmware release `simple-detector-1.2.11-selector-categories`
- Shared package SHA-256 `eaebb617bdcf58e2d87b090e457bb997a8478e631c205e07118acdcf71759936`

## Changes implemented

Removed the Configuration category from **Touch Power ON Enabled** so that Home Assistant lists the switch under Controls. This is the only firmware configuration change. Its ID, name, saved state policy, and both engines' gating behavior are preserved. The four lamp-specific YAMLs match 1.2.11. Production and reference packages match.

## Deviations from the requested design

None.

## Verification

The baseline test reproduced the Configuration category. The candidate asserts an uncategorized switch and retains all eight other category assertions for every lamp.

- ESPHome 2026.8.1 configuration and compilation exited 0 for BS, MS, Master and Comp. Each expanded configuration left Touch Power ON Enabled uncategorized and retained its restore mode and the eight other verified categories. Staged input hashes match the production settings.
- The full wrapper exited 0 with all 570 checks across 19 suites and the expected Comp persistence skip. Commands, exit codes, hashes, and output are included with the release.

## Remaining limitations

The Home Assistant device page still needs validation after installation. No physical lamp was deployed.

## Recommended physical tests

Use the included protocol to check the switch under Controls and verify its existing behavior and saved setting. Starting from 1.2.11, only the shared package needs replacement.
