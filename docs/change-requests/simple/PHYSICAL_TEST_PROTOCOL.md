# BS pilot for the experimental simple detector

The new firmware boots with the verified detector selected. On **BS**, open an ESPHome INFO log, then turn on **Touch Test - Simple Detector** in the diagnostic switches. The switch resets to OFF after a reboot. Turning it off selects the verified detector again. Change modes with your hand clear of the lamp and let the signal settle before testing again. Use the waveform capture switch as before. Keep the hand marker off unless you are explicitly testing marked behavior.

Start with the four checks below. Use one 20-second clip per attempt and leave a few seconds before and after the action. You do not need to time your touches precisely. For each attempt, record or note the clock time, level, intended action, and what the lamp did. Include missed or unexpected actions.

1. **HA-only changes.** With hands off the lamp, record OFF→L3, L3→L1, L1→L2, and L2→OFF, one change per clip. The relay should move only as instructed.
2. **Quick and ordinary touches.** On L1 or L2, try three ordinary short taps and three ordinary long holds. Short taps should toggle power. Ordinary long holds should step brightness. Restore the starting state through HA between clips when needed.
3. **Clearly overlong holds.** Do two deliberate five-count holds. The lamp should take no action on release. A hold near the upper cutoff may classify either way and should be labeled approximately.
4. **Touches after a relay change.** Record a short tap roughly one or two seconds after an HA change into L1, L2, or L3. Repeat each trial rather than retrying within a clip. Note any touch that starts before the last relay transition.

Save the unfiltered ESPHome text logs. The experimental detector writes `touch_simple RESULT` or `NO_RETURN` alongside the existing `touch_wave` capture. Those records provide the outcome and edge timestamps for the experimental detector. The existing state and reference fields in `touch_wave` still describe the verified engine. Both detectors use the same physical relay scripts.

If BS behaves as expected, repeat the HA-only and settled-touch checks on MS. Save double-tap tests separately and try those only after the ordinary BS tests. Switch the experimental detector off if it produces an unexpected relay action.
