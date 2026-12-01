# Master Arduino trial

Use Master for this trial. Before taking measurements, verify that Home Assistant can control Master and step through brightness levels. Master will no longer act as a Bluetooth proxy during this trial.

Keep the simple engine selected, Stepped OFF Rise on, Double Tap off, and OFF Minimum Peak at 80. Keep the ON Minimum Peak at the previous value (70 in the comparison log). Write down the settings and leave them fixed while comparing logs.

1. Let Master sit OFF for several minutes. Start waveform capture and allow a few seconds of untouched signal. Attempt several short turn-ons from the same place on the lamp as before, then repeat at the locations that have missed. Record each attempt's approximate time, location, and result. Restart the capture for each group as needed. It lasts about 20 seconds.
2. Repeat on one or more brightness levels. Try ordinary quick touches, holds close to a second, and clearly longer holds. Record the intended action and the result. The firmware logs its measured duration.
3. Capture several Home Assistant relay changes with no hand contact. Let Master sit OFF without touch input and check for unexpected turn-ons.
4. Return the new waveform log and the approximate event times. Compare idle readings, signed change from the local baseline, first and second step sizes, and intervals between distinct readings against the previous Master log, grouped by relay state.

The framework and BLE configuration both change in this trial. Any change in raw readings applies to the combined configuration. A controlled follow-up would be needed to isolate either factor.
