# Touch Lamp

I use Home Assistant and had four metal lamps I wanted to make smart. One uses a one-way bulb, and the other three use three-way bulbs. I wanted to control them by touching the lamp. I documented the original [one-way lamp](https://community.home-assistant.io/t/howto-make-a-smart-touch-lamp-with-esp32s3-and-a-relay/670309) and [three-way lamp](https://community.home-assistant.io/t/how-to-make-a-dumb-3-way-bulb-lamp-smart/668281) builds on the Home Assistant Community forum.

The ESP's touch pin is wired directly to the lamp's metal surface. The lamp acts as a touch electrode. Touching it changes the reading at the ESP pin, and the firmware looks for a pattern that matches a touch. A short touch toggles power. A long touch steps through brightness on the three-way lamps. The Comp lamp has one powered level.

Nearby electrical equipment, including the HVAC system in my home, can affect the readings. That makes it hard to distinguish touches from noise. One of the three-way lamps originally used an ESP32. I switched it to an ESP32-S3 after finding that the S3 gave me stronger touch signals.

I wrote the first version of the firmware. It worked reasonably well, but I had to adjust the touch threshold periodically. I decided to see whether AI could improve it. The first AI-assisted implementation tracked the signal baseline. It did a good job detecting touches once calibrated, but sometimes took more than 10 seconds to find a usable baseline. That version is still available through the **Touch Test - Original Engine** switch in Home Assistant.

After a couple of weeks of testing, I asked AI to build something closer to my first implementation. The resulting **Simple Engine** is now the default. It uses recent readings as a local reference and looks for a sharp change in either direction. Once a touch is detected, it uses the signal's return toward its starting level to measure the gesture.

For one of the three-way lamps, the initial rise of an OFF touch often spanned two readings. **Touch Test - Stepped OFF Rise** lets the next distinct reading confirm a sharp first step if it continues in the same direction and clears the gate. This only applies while the lamp is OFF. With that switch enabled on the one lamp, all four do a good job detecting short touches to turn on.

I also found that touch polarity can reverse. Sometimes the reading rises during a touch, and sometimes it falls. On one lamp, I could reverse the polarity by touching the lamp and a nearby laptop at the same time while both were plugged into the same wall outlet.

The firmware handles touches locally and exposes controls and diagnostics to Home Assistant. The **Touch OFF Minimum Peak** and **Touch ON Minimum Peak** sliders set separate thresholds for the two states. I use the Simple Engine because it responds well to closely spaced touches. I use **Touch Power ON Enabled** on the bedroom lamp to prevent touch-triggered turn-ons at night. Since switching to Simple, I haven't observed noise turn any of the lamps on.

Waveform capture shows what the detector saw during a test. The peak recommendation fields can suggest threshold values once the firmware has enough data. In testing, BS produced both recommendations.

I use ESPHome Device Builder on Home Assistant OS. Put the shared package at `/config/esphome/packages/touch_engine_adaptive.yaml`. The lamp-specific YAML files are examples you can adapt to your hardware.

## Lamp configurations

All four YAML configurations use the `esp32-s3-devkitc-1` board and include [the shared touch engine](packages/touch_engine_adaptive.yaml).

| Configuration | Framework | Touch GPIO | Relay GPIOs | BLE proxy |
| - | - | - | - | - |
| [BS](bs_lamp.yaml) | Arduino | 5 | 7, 9 | Off |
| [MS](ms_side_touch_lamp.yaml) | Arduino | 5 | 7, 9 | On |
| [Master](master_bedroom_lamp.yaml) | Arduino | 5 | 7, 9 | Off in the current trial |
| [Comp](comp_room_lamp.yaml) | ESP-IDF | 13 | 7 | On |

I include a Bluetooth proxy on a couple of lamps to bring nearby devices, such as Govee buttons and thermometer/hygrometers, into Home Assistant. Touch detection works independently of Bluetooth. The proxy could also help with room-level presence detection in the future.

Start with one of the lamp-specific YAML files and adapt it to your hardware. Review the device name, local network settings, and relay wiring before using a configuration on another lamp. For a shared-engine-only update, replace `/config/esphome/packages/touch_engine_adaptive.yaml` and compile each intended lamp with its own YAML.

## Set up an ESPHome build environment

The firmware was compiled on Linux with **Python 3.14.4** and **ESPHome 2026.8.1**. You need Bash, Python with virtual environment support, and network access for the initial toolchain downloads. Run these commands from the checkout or extracted release directory.

```bash
python3 -m venv .venv-esphome
.venv-esphome/bin/python -m pip install -r requirements-esphome.txt
cp -n secrets.example.yaml secrets.yaml
.venv-esphome/bin/esphome config master_bedroom_lamp.yaml
.venv-esphome/bin/esphome compile master_bedroom_lamp.yaml
```

The example secrets support local build validation. Use your own deployment values in your local `secrets.yaml` when needed. Substitute the YAML for the lamp you want to build.

## Run native regression tests

Use a separate virtual environment and install a C++17-capable `g++` through your system package manager.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install 'PyYAML==6.0.4' 'pytest==9.2.0'
```

| Command | When to use it | Checks |
| - | - | -: |
| `./run_regression.sh` | During routine development for a quicker check of core behavior, persistence, responsiveness, and package structure. | 355 |
| `./run_regression.sh --full` | Before a release or when changing gesture detection, diagnostics, calibration, or replay behavior. Also use it to verify a rebuilt checkout. | 577 |

The full run includes the baseline and 222 supplemental checks. The [bundled waveform fixtures](regression/fixtures/waveforms/README.md) provide the data needed by the field replays in a fresh clone. Use `./run_regression.sh --help` to list individual suites.

Both modes check that production YAMLs match the references and write results to `regression/fresh-results/`. Run suites serially because the native harness shares generated files. One Comp persistence skip is expected. ESPHome compilation and physical lamp testing are separate from this wrapper.

## Using the touch controls

- **Touch Power ON Enabled** allows either engine to turn an OFF lamp on by touch. Switching it off still allows Home Assistant control and touches while the lamp is already on.

- **Touch Double Tap Required To Turn On** selects the double-tap behavior. Check the live switch state before comparing touch trials.

- **Touch Test - Stepped OFF Rise** allows a sharp first edge and a confirming second reading to qualify an OFF touch. This is useful on Master. Leave it enabled on Master if it improves turn-ons in your installation.

- **Touch Test - Original Engine** selects the original adaptive detector. Leave it off to use the Simple Engine. In Simple mode, adaptive calibration is paused. Switching to Original starts live reference verification.

In Simple mode, peak recommendations are evaluated while idle at least 30 minutes apart. Each state needs 20 accepted gestures plus either five qualifying rejected signals or four cumulative hours of measured idle time. OFF uses its own state. ON needs enough data at each powered brightness level. The adviser also needs a margin between noise and weaker accepted touches. History clears on reboot.

## Diagnostics

All four controls are available with the Simple Engine selected. With firmware 1.2.13 or later, the lamp web page also shows **Wi-Fi Signal Strength**, refreshed every 30 seconds in dBm. Values closer to zero are stronger. This internal sensor stays on the lamp web page.

| Diagnostic | What it records and when to use it |
| - | - |
| **Calibration Experiment Diagnostics** | Publishes roughly one-second signal summaries, including the raw median, range, and time since the relay changed. Use it to see how the signal settles or drifts. Adaptive calibration stays paused in Simple mode. |
| **Dump Touch History** | Writes up to about three minutes of one-second summaries to the device log. Use it just after a missed touch or lag episode when waveform capture was off. The summaries can show a sustained shift but may hide the shape of a quick touch. |
| **Touch Diagnostic Trace** | Logs periodic signal status and `SIMPLE_PEAK_STATS` at the advisory check. Use the accepted and rejected counts by relay state to see whether the lamp has enough observations to recommend an OFF or ON peak minimum. |
| **Touch Test - Waveform Capture** | Logs raw sensor readings, relay state, touch reference, and detector state about every 50 ms for up to 20 seconds. Use it for missed, misclassified, or delayed touches, especially in rapid succession. |

When collecting a waveform, start the capture before the test and note the approximate time, starting brightness, intended gesture, and observed lamp action. For rapid touches, note their order so the log can be matched to the individual attempts.

## Tune peak thresholds with a guided session

### Start with working thresholds

For a new setup, start at **Touch OFF Minimum Peak = 90** and **Touch ON Minimum Peak = 50**. Existing lamps restore their saved values. If your current settings already work well, write them down before experimenting.

- If intentional touches consistently miss **at onset**, lower the slider for the lamp's starting state one increment at a time. OFF changes in steps of 5 and ON in steps of 2. If the log shows the touch cleared the gate and was rejected for duration, lowering the slider won't fix that rejection.

- If the lamp turns on without a touch, raise **Touch OFF Minimum Peak** one increment at a time. For unwanted touch actions while the lamp is already on, adjust **Touch ON Minimum Peak**.

- Once ordinary touches work reliably, leave the sliders fixed while collecting test data.

### Run a guided touch session

Enable **Touch Test Session** in Diagnostics with the Simple Engine selected. Leave **Touch Power ON Enabled** on and **Double Tap** off for the guided cycles. Start with the lamp OFF and press **Start Touch Test Cycle** just before the first short touch. Press **Mark Next Test Touch** before each subsequent touch. Wait for the lamp's action before marking the next attempt.

On a three-level lamp, do one short touch from OFF, one long touch at each brightness level, then one short touch to turn it OFF. On a single-level lamp such as Comp, use short, long, short. A long touch on Comp can be accepted without changing the lamp output. If an intended touch is actually missed, press **Missed Test Touch** promptly to record up to four seconds of preceding samples. If a miss or wrong action leaves the lamp at the wrong level, return to OFF and start a fresh cycle.

For an initial comparison, aim for about ten cycles spaced through the day and two quiet windows between midnight and 5 a.m. The lamp works normally between cycles. Keep the `touch_test` and `touch_simple` entries with their Home Assistant timestamps and note any intentional use overnight. Turn the session off when you finish collecting. These labels are helpful if you collect the logs during the test and do offline analysis.

### Read the advisory and try a recommendation

The Simple Engine collects evidence during ordinary use with **Touch Test Session** off. A guided session adds labels for offline analysis. Use these diagnostics on the lamp's ESPHome web page to see which levels still need evidence.

- **Touch Peak Advice Accepted Samples** shows progress toward 20 touches per state. **L2 18/20** means two more accepted touches at level 2.
- **Touch Peak Advice Rejected Samples** shows progress toward five qualifying rejects per state.
- **Touch Peak Active Time Remaining** shows the idle minutes still needed when a state has fewer than five rejects. **L2 45 min** means leave level 2 on and undisturbed for roughly another 45 minutes. Minutes accumulate across visits, and the display shows zero after four measured idle hours or five qualifying rejects. Comp has just OFF and ON.

Give each level that still needs minutes some undisturbed time, preferably including an overnight period if practical. The timer pauses during settling or touch activity. Even with all counts complete, the adviser needs enough separation between the measured noise and accepted peaks to suggest a value. **Touch Diagnostic Trace** logs exact sample counts, idle minutes, and the measured idle peak at the next advisory check.

If a recommendation appears, write down the old slider setting and try the recommendation manually. Change one slider at a time and repeat normal touches and idle observation. Restore the previous value if reliability worsens. The adviser leaves the thresholds under your control.

## Useful things to know

### Enable ESPHome device logs in Home Assistant

1. In **Settings → Devices & services → ESPHome**, open the lamp's integration options using the gear icon. Enable **Subscribe to logs from the device** and save.

2. In **Developer tools → Actions**, select **Set logger level** and switch to YAML mode.

3. Paste this YAML and select **Perform action**.

```yaml
action: logger.set_level
data:
  homeassistant.components.esphome: info
```

This lets Home Assistant include ESPHome information-level messages in its logs. The action's setting lasts until Home Assistant restarts. [ESPHome log subscription](https://www.home-assistant.io/integrations/esphome/#obtaining-logs-from-the-device) · [Home Assistant Logger](https://www.home-assistant.io/integrations/logger/)

### Capture lamp logs to a file

On Home Assistant OS, I use a terminal with access to the `ha` command and the `/config` directory. This example follows the Core logs, filters them to BS, MS, and Master, and appends each matching line to a separate file.

```sh
nohup sh -c '
  ha core logs --follow |
    awk "/bs-side-touch-lamp|ms-side-touch-lamp|master-bed-touch-lamp/ { print; fflush() }" \
    >> /config/touch-lamps-level-261203T1718.log
' > /config/touch-log-capture-status.log 2>&1 &
```

Change the lamp names and output filename as needed. The second file collects command errors and status messages.

## Releases and verification

Git tag **`v1.0.2`** marks the source and documentation for firmware **1.2.17**, built from firmware commit `bf62d83`. See the [1.2.17 implementation report](docs/change-requests/quiet-time/IMPLEMENTATION_REPORT.md) for verification and field test details. The complete release ZIP includes all four YAMLs, the shared package, the incremental diff, build and regression evidence, an implementation report, and physical test instructions. Verify the downloaded files from the directory containing the release's `SHA256SUMS`.

```
sha256sum -c SHA256SUMS
```

Browse [implementation reports and physical test protocols](docs/change-requests/README.md) in the repository. Keep credentials, local diagnostics, generated firmware, and build caches outside published source. Physical test results depend on the lamp, wiring, and installation.

For development handoff, read [HANDOFF.md](HANDOFF.md) and [STATUS.md](STATUS.md). See [CODEX_START.md](CODEX_START.md) to resume the project in Codex.
