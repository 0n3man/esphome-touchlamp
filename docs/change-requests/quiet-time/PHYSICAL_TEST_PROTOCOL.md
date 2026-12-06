# Quiet-time peak advice field test

1. Record **Touch OFF Minimum Peak** and **Touch ON Minimum Peak** before installing. Use the Simple Engine with touch detection enabled. The guided test switch can stay off. Keep touch power-on enabled if collecting OFF evidence.
2. Open the lamp's ESPHome web page. Find **Touch Peak Advice Accepted Samples**, **Touch Peak Advice Rejected Samples**, and **Touch Peak Active Time Remaining**. Check that Comp shows OFF and ON, while three-level lamps show OFF and L1 through L3.
3. Pick a state with fewer than five rejects. Leave the lamp undisturbed in that state for several minutes, change to another state, and return later. Confirm that its remaining time resumes where it left off. Continue through an overnight window if practical, until the quiet state reaches zero remaining minutes.
4. Collect 20 accepted touches per state during ordinary use. OFF uses short touches. Give the adviser an idle check to calculate. If a recommendation remains unavailable, enable **Touch Diagnostic Trace** and record the next `SIMPLE_PEAK_STATS` entries. Include OFF and all ON levels when investigating missing ON advice.
5. Try one recommended slider value at a time. Check weak, ordinary, and long touches as well as quiet intervals. Restore the prior value if false actions or missed touches increase.
