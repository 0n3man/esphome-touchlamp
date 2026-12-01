# Engine isolation field trial

Use the same lamp, thresholds, switch settings and touch locations as the previous release. Start with the Simple Engine selected. In particular, keep the saved Stepped OFF Rise setting when comparing Master.

1. Before enabling waveform capture, record the web diagnostics **Touch Max Loop Interval**, **Touch Loops Over 75ms**, **Touch Loops Over 100ms**, and **Touch Loop Samples**. They are cumulative since boot and update every 30 seconds. Compare counter deltas over similar test periods. For the maximum, compare fresh boots over similar periods.
2. Try ordinary short and long touches after idle and after Home Assistant changes lamp state. Record any delay between contact, release and the lamp action. Use an opt-in waveform capture around a repeatable lag episode. Note timestamps and intent. The waveform still logs raw readings, relay state, and the active detector's reference and state. Separate changes in raw sensor cadence from late loop invocations.
3. In Simple mode, check that calibration persistence reports **Paused while Simple Engine is active**. A Simple-mode run should produce no adaptive `CALIBRATION_EXTENDED` events. Look for `touch_simple` results. Verify wave capture, the hand marker and the regular timing counters.
4. With hands off the lamp, enable **Touch Test - Original Engine**. Wait for the live reference to become ready before testing a gesture. Return to Simple and verify that normal gesture handling resumes. Keep the same mode for each timed comparison.

The native harness checks behavior and scheduler counters with simulated time. Compare these diagnostics on a physical lamp to determine whether pausing adaptive processing reduces real lag.
