# Touch Lamp

ESPHome firmware for four ESP32-S3 capacitive-touch lamps. The firmware handles touch gestures locally and exposes lamp controls and diagnostics to Home Assistant. A short touch toggles power and a long touch steps through brightness on the three-level lamps. Comp has one powered level.

The **Simple Engine** is the default. It looks for a sharp signal change in either direction, then uses the return toward the starting level to measure the gesture. The web interface exposes the original adaptive engine, sensitivity sliders, a touch-to-power-on switch, and optional waveform capture. The recommended peak fields are diagnostics. They never change the sensitivity sliders.

## Lamp configurations

All four configurations use the `esp32-s3-devkitc-1` board and include [the shared touch engine](packages/touch_engine_adaptive.yaml).

| Configuration | Framework | Touch GPIO | Relay GPIOs | BLE proxy |
| --- | --- | --- | --- | --- |
| [BS](bs_lamp.yaml) | Arduino | 5 | 7, 9 | Off |
| [MS](ms_side_touch_lamp.yaml) | Arduino | 5 | 7, 9 | On |
| [Master](master_bedroom_lamp.yaml) | Arduino | 5 | 7, 9 | Off in the current trial |
| [Comp](comp_room_lamp.yaml) | ESP-IDF | 13 | 7 | On |

Start with the YAML for your hardware. Review the device name, local network settings and relay wiring before using a configuration on another lamp. Keep the `packages/` directory beside the lamp YAMLs. For a shared-engine-only update, replace `packages/touch_engine_adaptive.yaml` and compile each intended lamp with its own YAML.

## Set up an ESPHome build environment

The production candidate was compiled on Linux with **Python 3.14.4** and **ESPHome 2026.8.1**. You need Bash, Python with virtual environment support, and network access for the initial download of ESPHome and its build toolchains. Run these commands from the checkout or extracted release directory.

```bash
python3 -m venv .venv-esphome
.venv-esphome/bin/python -m pip install 'PyYAML==6.0.4' 'pytest==9.2.0'
```

| Command | When to use it | Checks |
| --- | --- | ---: |
| `./run_regression.sh` | During routine development for a quicker check of core behavior, persistence, responsiveness, and package structure. | 355 |
| `./run_regression.sh --full` | Before a release or when changing gesture detection, diagnostics, calibration, or replay behavior. Also use it to verify a rebuilt checkout. | 570 |

The full run includes the baseline and 215 supplemental checks. The [bundled waveform fixtures](regression/fixtures/waveforms/README.md) provide the data needed by the field replays in a fresh clone. Use `./run_regression.sh --help` to list individual suites.

Both modes check that production YAMLs match the references and write results to `regression/fresh-results/`. Run suites serially because the native harness shares generated files. One Comp persistence skip is expected. ESPHome compilation and physical lamp testing are separate from this wrapper.

## Using the touch controls

- **Touch Power ON Enabled** allows either engine to turn an OFF lamp on by touch. Switching it off still allows Home Assistant control and touches while the lamp is already on.
- **Touch Double Tap Required To Turn On** selects the double-tap behavior. Check the live switch state before comparing touch trials.
- **Touch Test - Stepped OFF Rise** allows a sharp first edge and a confirming second reading to qualify an OFF touch. This is useful on Master. Leave it enabled on Master if it improves turn-ons in your installation.
- **Touch Test - Original Engine** selects the original adaptive detector. Leave it off to use the Simple Engine. In Simple mode, adaptive calibration is paused. Switching to Original starts live reference verification.
- **Touch Test - Waveform Capture** collects about 20 seconds of raw readings in the device log. Note the approximate time, starting brightness, intended gesture and observed action when testing.

In Simple mode, peak recommendations are evaluated while idle at 30-minute intervals. OFF needs 20 accepted gestures and five qualifying below-threshold excursions in OFF. ON needs the same history at each powered brightness level. The firmware leaves a recommendation unavailable when the evidence is insufficient or the peak ranges overlap. History starts fresh at reboot.

## Releases and verification

The first production candidate is **1.2.8**, with firmware source at `8e477f4`. The complete release ZIP includes all four YAMLs, the shared package, the incremental diff, build and regression evidence, an implementation report, and physical test instructions. Verify the downloaded files from the directory containing the release's `SHA256SUMS`.

```bash
sha256sum -c SHA256SUMS
```

Browse [implementation reports and physical test protocols](docs/change-requests/README.md) in the repository. Keep credentials, local diagnostics, generated firmware, and build caches outside published source. Physical test results depend on the lamp, wiring, and installation.

For development handoff, read [HANDOFF.md](HANDOFF.md) and [STATUS.md](STATUS.md). See [CODEX_START.md](CODEX_START.md) to resume the project in Codex.
