# Touch Lamp engineering handoff

## Start here

Use the verified **1.2.13 firmware** in Git tag `v1.0.1`, firmware source commit `e3dfadc4eb6f51e05a93e77f4d3d328b73c06300`. Start from the repository `main` and read [README.md](README.md), [AGENTS.md](AGENTS.md), [TASKS.md](TASKS.md), and [STATUS.md](STATUS.md). The original threshold-onset release marks the historical import. The calibration correction and waveform work are already in the current history.

The [shared package](packages/touch_engine_adaptive.yaml) contains two detectors. **Simple is the default and the primary target for current touch behavior.** The `Touch Test - Original Engine` switch selects the original adaptive detector when on. That switch restores its saved setting, so verify its live value when analyzing logs. The Original Engine owns adaptive calibration and persistence. That work pauses with Simple selected, while waveform and shared diagnostics stay available. Switching back to Original starts live reference verification. Investigate Simple Engine gestures through `touch_simple` logs and familiar relay and waveform events. Preserve the original path as a fallback.

## Current behavior

- The Simple Engine uses a sharp edge in either polarity, a recent local baseline, and a return toward the starting level. It resets its detection state when the relay state changes.
- The opt-in Stepped OFF Rise path confirms a sharp first step with the next distinct same-direction reading within 350 ms if it clears the initial effective gate. Timing starts at the first edge after confirmation. The setting persists and defaults off on first use. It has helped Master in physical trials.
- With Double Tap off, Master, BS and MS use a 300 ms minimum, 1,000 ms short/long split and 3,000 ms maximum. Comp has its own cutoff. Double Tap changes gesture timing. Use the actual per-lamp settings to interpret results.
- Touch Power ON Enabled gates touch actions while the lamp is OFF for both engines. Home Assistant control and touches while ON remain available.
- Each engine has its own advisory history for the read-only OFF and ON peak recommendations. The actual sliders remain manual. Simple requires 20 accepted gestures per relevant state and an adequate gap between weak touches and measured noise. The noise evidence can come from five qualifying below-threshold excursions or four cumulative hours of measured idle time per state. ON advice requires the counts at each powered level. Review runs at 30-minute intervals in idle. History clears on reboot.
- Waveform capture is opt-in and runs for about 20 seconds. Record approximate contact times, starting state and intended gesture. Distinguish measured timing from human counts and compare raw signals within the same relay state.

## Fleet and release work

The [lamp configuration table](README.md#lamp-configurations) describes the current builds. Preserve the per-lamp YAMLs, relay scripts, and Home Assistant integration unless a change is explicitly approved. Master currently has the Arduino trial with BLE disabled. BS has no BLE proxy, and MS and Comp retain theirs.

Run the [native and ESPHome checks](README.md#run-native-regression-tests) and keep the production and reference YAMLs byte-identical for release verification. The 1.2.13 firmware passed all 570 checks with the expected Comp persistence skip, as well as configuration and compilation for all four lamps. See the [implementation report](docs/change-requests/wifi-signal/IMPLEMENTATION_REPORT.md) and [test protocol](docs/change-requests/wifi-signal/PHYSICAL_TEST_PROTOCOL.md).

Master can still miss a weak first touch that never crosses the amplitude gate. Near-boundary gestures can change classification as raw readings arrive, and the advisory fields may stay unavailable in normal use. Use a new marked capture to investigate a specific miss before changing thresholds. Follow the deployment authorization in [AGENTS.md](AGENTS.md).
