# Common touch engine derived from v65

All four lamps include `packages/touch_engine_adaptive.yaml`. This package retains the v65 state machine, dual-polarity detection and recovery, v52 noise learning, v58/v59 provisional references, v62 bounded OFF calibration, release protection, history and diagnostic controls.

## Installation
Back up your four existing lamp YAML files. Copy `packages/touch_engine_adaptive.yaml` to `/config/esphome/packages/`. Copy the four lamp YAML files to `/config/esphome/`. Verify each configuration with ESPHome before flashing.

## Critical differences
* ESP32-S3 raw touch values are divided by 500 before the v65 detector sees them; classic ESP32 uses a scale of 1. This is an initial engineering normalization, **not calibrated or hardware-validated**. Tune using raw logs and observed touch amplitudes.
* The engine dynamically detects BOTH touch polarities on every lamp; no fixed polarity setting.
* Master bedroom has two short taps for power; others have one. Long press on computer room publishes `long_press`.
* The computer-room lamp uses only OFF and ON relay states; the other lamps use all four states.
* The package retains v65's OFF minimum peak controls, currently named BS Touch OFF/ON Minimum Peak for compatibility. For v65's documented strict OFF behavior, set OFF minimum peak to 90 in Home Assistant.
* The initial v65 algorithm is unchanged except for hardware input scaling, relay-state abstraction, gesture action dispatch and double-tap window parameterization.

## Validation status
YAML parsing and source-level consistency checks were performed. **ESPHome compile and real hardware tests were not performed.** The S3 scale is a hypothesis requiring validation; do not deploy all four at once. Start with the BS ESP32 and compare with your known-good v65 build, then test S3 lamps.

## Gesture validation correction (November 22, 2026)
- Both OFF and ON Home Assistant minimum-peak controls now gate ALL gestures, including long touches, based on the relay state at the start of the gesture. No 2-count negative-direction exception.
- Gestures outside the existing 300ms minimum and 3000ms maximum are rejected. Holds exceeding 3000ms enter the overlong-discard state without triggering an action.
- Short touches are less than 1000ms; long touches are 1000 through 3000ms. Actions only occur after release validation.
- No calibration, noise learning, or recovery routines were intentionally changed.
- YAML syntax and semantic structure were checked; an ESPHome firmware compile and hardware test have not been performed.

## BS hardware configuration correction
- `bs_lamp.yaml` now comes from the supplied latest `bs-side-touch-lamp.yaml`, NOT the earlier classic ESP32 file. It retains ESP32-S3 DevKitC-1, Arduino framework, GPIO5, raw scale 500, Wi-Fi/IP, and the supplied lamp entities/actions.
- Only two substitution changes: `short_touch_ms` 1100 -> 1000 (agreed timing), and `touch_power_taps: 1` added because the shared engine requires it.
- The supplied file has been preserved under the stable `bs_lamp.yaml` package filename.
- No firmware compilation or hardware validation has been performed.

## BS diagnostic and wait-release correction (November 22, 2026)
- `BS Touch Raw` now reports the same normalized hardware reading as `Touch Raw` (ESP32-S3 input divided by `${touch_raw_scale}`). Previously `BS Touch Raw` showed the raw hardware counter (~1.3 million).
- Recovery from a stranded wait-release state now accepts a stable baseline shift in **either** direction, rather than only shifts above the gesture origin. The existing 15-second timeout, 60-sample stability check, 45-count spread limit, hand marker guard, relay stability guard, and no-action behavior are retained.
- Hand-marker status logs now show normalized readings as well.
- This is an automatic recovery after a lockout, not an instantaneous release detector. A sustained physical touch during recovery can still interfere with stable-window detection.
- Source YAML parsed successfully. Firmware compile and on-device tests have **not** been performed.
