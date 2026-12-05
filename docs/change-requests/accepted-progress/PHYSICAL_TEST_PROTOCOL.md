# Accepted and rejected peak advice progress

Finish current recommendation trials before installing, since the reboot clears sample history.

1. On the lamp's ESPHome web page with Simple selected, verify **Touch Peak Advice Accepted Samples** and **Touch Peak Advice Rejected Samples**. OFF and each installed brightness level start at 0/20 and 0/5. Comp shows one ON state.
2. Perform confirmed short touches from OFF and ordinary touches at several ON levels. Confirm that the accepted display increases under the state where each gesture started. The display stops at 20/20. Rejected samples use the separate 5/5 display.
3. If desired, compare both displays with the exact counts from **Touch Diagnostic Trace** at the next Simple advisory check. Verify the new field remains internal and absent from Home Assistant.
4. To test an existing recommendation, record the prior setting and change one slider at a time. Observe normal use and quiet periods before deciding to keep the change.
