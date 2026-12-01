# Master OFF threshold diagnostic

Install the diagnostic build on Master. Keep **Touch Test - Original Engine** OFF. Leave **Touch OFF Minimum Peak** at the value you currently see. Note that displayed value and whether **Stepped OFF Rise** and double tap are enabled. The build does not change their behavior.

1. Open an ESPHome INFO log. With Master OFF, enable **Touch Test - Waveform Capture**. It stops automatically after 20 seconds. Start each clip a few seconds before touching.
2. Try one ordinary short touch from OFF. Record the clock time and whether the lamp turned on. Capture a miss and a success if both occur. Return Master to OFF through HA between clips and allow the new level to settle.
3. Send the unfiltered device log and the slider value shown at the time. A picture of the Master slider is useful. If practical, keep other diagnostic trace switches OFF while capturing.

Look for **OFF_SETTINGS** at capture start. Its `slider` is the number read by the detector on Master. **OFF_GATE** records the live slider, effective gate, signal displacement, latest raw step, whether it passed the slope check, and the candidate decision. For a stepped confirmation, the effective gate is the one recorded at the first step. **RESULT** records the final outcome and the minimum captured at onset. A gate marked accepted means the candidate started. The detector still has to confirm release and pass the duration checks before it acts.
