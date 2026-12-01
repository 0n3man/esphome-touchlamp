# Touch waveform test protocol

Start with BS. Repeat on MS after one BS file has been checked for complete capture records. Use the diagnostic release. The existing touch engine and relay actions are active throughout these tests.

## Capture setup

1. Open a continuous ESPHome device log at INFO before switching on the diagnostic capture. Save the original text, including `touch_wave`, `hand_marker`, `control_trace`, and relay and gesture messages. Use a single log viewer if possible. Leave Touch Diagnostic Trace and Calibration Experiment Diagnostics off to reduce traffic. Record the lamp, firmware version, touch thresholds, double-tap setting, and any automation left running.
2. Use **Touch Test - Waveform Capture** in the lamp's diagnostics. It records for up to 20 seconds, or until switched off. Expect `BEGIN`, numbered `S` samples about every 50 ms, and `END`. Verify that each clip includes at least 2–3 seconds of undisturbed signal before the intended touch or HA command and at least three seconds after release. An END with missing sequence numbers indicates lost log lines. Save that clip and mark it as incomplete.
3. Use a simple run sheet with a clip label, initial lamp level, intended action, approximate hold time, and observed lamp response. Write down **every attempt**, including those with no response. Note nearby noise or other actions. A phone video showing the hand and lamp is useful around the classification boundary. Keep the original video timing or record the contact and release times against the clip start.

## Test clips

Run one maneuver per clip. Restart capture between clips. Use the existing **Touch Test - Hand Contact** marker if convenient. Switch it on just before contact and off just after release. Record when the marker was late, early, or missed. The marker already affects some calibration and recovery decisions. Repeat the early-after-relay trials with the marker off and label contact and release from the video or an observer. Those pairs help distinguish ordinary behavior from behavior while marked.

| Set | What to do |
|---|---|
| Settled touches | On OFF, L1, L2, and L3, take two short touches around 0.5–0.7 s and two long touches around 1.4–1.8 s. Re-establish the starting state and allow it to settle before each clip. Include a normal light touch and a firm touch. Record whether you used double tap, and keep such clips labeled separately. |
| No-touch relay controls | Use HA to switch from OFF to L3, L3 to L1, L1 to L2, and L2 to OFF. Make one capture per transition, twice each. Keep hands away before and after the command. These provide examples of relay steps and subsequent disturbances that should produce no touch detection. |
| Touches after a relay change | Use HA to switch into the target level, then attempt one short touch with roughly 1 s, 2 s, or 3 s of separation from the command. Record the actual timing when available. Start with OFF→L3 and L2→OFF. Repeat on L1 and L2 if the first batch is clean. Do not retry a missed touch within that clip. |
| Hands-off at a constant level | Collect one full 20-second clip in each state with no relay command and no hand near the lamp. Repeat during a naturally noisy period if practical. |
| Duration boundary | Once the earlier clips are complete, use independently timed attempts just below and just above the configured short/long boundary. For a 1 s boundary, try about 0.85, 0.95, 1.05, and 1.15 s. Record the waveform and external timing even when the action is wrong. |

Send back the unfiltered text logs and the run sheet. Include any clips in which the capture started late, the marker was missed, or the lamp performed an unexpected action. The diagnostic logs do not contain independent contact labels. The run sheet and any external timing provide those labels.

The samples carry uptime in milliseconds (`t`), capture ID and sequence number, live relay level (`relay`), the hand-marker flag (`hand`), scaled raw sensor value (`raw`), the active engine reference (`ref`), and engine state code (`state`). The sampler reads the latest available sensor value. Repeated values can reflect the sensor's update cadence. The observer interval is separate from the engine interval, so use the logged timestamps and keep all transition and action messages.

## Run sheet example

| Clip or BEGIN uptime | Starting level | HA command | Intended touch | Measured contact/release or delay | Marker used | Observed response |
|---|---|---|---|---|---|---|
| BS-01 | OFF | None | Short, about 0.6 s | See video | Yes | Turned ON |
| BS-02 | L2 | Turn OFF | None | HA command about 4 s after BEGIN | No | Turned OFF only |
