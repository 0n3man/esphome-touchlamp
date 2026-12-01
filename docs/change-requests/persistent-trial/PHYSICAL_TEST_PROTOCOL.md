# Master stepped OFF rise trial

Install this build on Master only for the trial. The simple detector is the default when no selection is saved. **Touch Test - Original Engine** now restores its last setting. Set it to OFF before this trial. **Touch Test - Stepped OFF Rise** defaults to OFF when no setting is saved and restores the last selected state after reboot. Turn it ON for the trial and OFF to compare with the prior simple detector.

## Compare OFF taps

1. Open an ESPHome INFO log and record Master's current **Touch OFF Peak Minimum**, double-tap setting and Wi-Fi conditions. Keep those settings and the lamp placement the same for both halves of the comparison. The replay used 90 counts. It helped through 110 counts and did not recover the first missed waveform at 120.
2. With **Stepped OFF Rise** OFF, try five ordinary short touches from OFF. Use waveform capture and allow a couple of seconds before touching. After a successful ON action, turn Master back OFF through HA and let the signal settle before the next clip.
3. Turn **Stepped OFF Rise** ON and repeat five comparable short touches. Save successful attempts and misses. You do not need to time your touches precisely. Record the clock time, switch position, what you intended and what happened. If Master requires double tap, do the same paired gesture in both runs.
4. With the trial switch ON, record one hands-off HA OFF→ON and ON→OFF cycle, plus a couple of normal touches while ON. The new rule applies only while OFF. Also record a short hands-off OFF clip to look for false power-on.

In the unfiltered log, `touch_simple STEPPED_OFF` means the second raw rise confirmed a candidate. The later `RESULT` line is what tells us whether the candidate was accepted or rejected. Save the waveform text alongside your notes. If Master ever turns itself on unexpectedly, turn **Stepped OFF Rise** OFF and keep the log.

No change to Wi-Fi, BLE proxy, touch thresholds or relay scripts is required. Keep those variables fixed during the comparison.
