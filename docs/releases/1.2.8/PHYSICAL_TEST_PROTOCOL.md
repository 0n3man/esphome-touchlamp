# Simple Engine peak recommendation trial

Leave the Simple Engine active and the actual OFF and ON thresholds at their normal settings. Use the lamp normally and cycle through its brightness levels. Verify basic turn-on, brightness, and turn-off actions as usual.

The fields **Recommended Touch OFF Peak Minimum** and **Recommended Touch ON Peak Minimum** are diagnostic. They can stay unavailable if there are too few qualifying gestures, or if the accepted and rejected peaks leave too little separation. OFF needs 20 accepted and five qualifying below-threshold excursions. ON needs those counts at each available brightness level. On Comp, that means one ON level. A short pulse that fails duration does not qualify.

The lamp evaluates recommendations while idle at 30-minute intervals. Enable touch diagnostics if you want to record the `SIMPLE_PEAK_STATS` counts. Note the uptime, recommendation fields, and actual slider values if a recommendation appears. The history starts empty on reboot. Leave both actual sliders as set while verifying this release.
