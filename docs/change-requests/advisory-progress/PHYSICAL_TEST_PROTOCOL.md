# Peak advice progress and tuning

Finish any current evidence collection before installing this update. Rebooting clears the active lamp's recommendation history. Follow the README's **Tune peak thresholds with a guided session** section for the test sequence and slider adjustments.

1. After an authorized installation, open the lamp's ESPHome web page with Simple selected. Look for **Touch Peak Advice Rejected Samples**. Fresh counters should show OFF and each available ON level as 0/5. Comp has a single ON entry. Verify the internal sensor stays off Home Assistant's device page.
2. Use the lamp normally and run guided cycles with the actual sliders held steady. If a level is below 5/5, give it undisturbed time in normal use. Check that the display rises when the detector observes qualifying below-threshold events. A quiet level may remain at zero.
3. For a cross-check, enable Touch Diagnostic Trace and compare the display with the next `SIMPLE_PEAK_STATS` lines. The web display caps each count at 5/5. The trace reports the actual counts. A full count also needs adequate accepted observations and separation before a suggested threshold appears.
4. Record the old slider value and try any recommendation one setting at a time. Validate ordinary gestures and watch for unwanted actions during idle periods.
