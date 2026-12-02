# Implementation report — Wi-Fi signal diagnostic

- Release version `simple-detector-1.2.13-wifi-signal`
- Firmware source commit `e3dfadc4eb6f51e05a93e77f4d3d328b73c06300`
- Previous firmware release `simple-detector-1.2.12-power-control`
- Shared package SHA-256 `88a84275d0bee0d43e1d13ce3153940c4fd940fe03b27222fc3a83faff34d8f5`

## Changes implemented

Added ESPHome's built-in `wifi_signal` sensor to the shared package, named **Wi-Fi Signal Strength**. It reports RSSI in dBm every 30 seconds. The sensor is internal and the existing web server configuration exposes internal entities. The shared package serves all four lamps. No lamp-specific YAML, networking parameters, or gesture logic changed.

## Deviations from the requested design

None.

## Verification

The 1.2.12 baseline check confirmed the sensor was absent while internal web display was already enabled. The candidate matched the expected sensor declaration for all four lamp configurations. Production and regression reference YAMLs match exactly.

- `./run_regression.sh --full` exited 0 with 570 checks across 19 suites and the expected Comp persistence skip. The full output and source hashes are included with the release.
- All four ESPHome 2026.8.1 configuration and compile commands exited 0. The merged output verified a 30-second internal dBm sensor and internal web display for all four lamps. Staged source hashes matched the release.

## Remaining limitations

The RSSI reading describes the connected Wi-Fi access point. It does not measure electrical interference on the touch input. The web display and actual RSSI on the lamps remain to be checked after an authorized installation. No physical device was deployed.

## Recommended physical tests

Open each lamp's web interface and look for Wi-Fi Signal Strength within one update interval. Compare readings before and after moving nearby adapters while leaving the lamp and network connection as consistent as possible. Use the included protocol for touch and Home Assistant checks.
