# Guided threshold test

Keep the Simple Engine selected, Double Tap off, and Touch Power ON Enabled on for guided cycles. Keep both peak sliders and Stepped OFF Rise at their usual settings. Start a Home Assistant log capture before turning **Touch Test Session** on. Let it run for a few seconds before your first attempt.

1. Start with the lamp OFF. Press **Start Touch Test Cycle**, then make one short touch. Wait for the action.
2. Press **Mark Next Test Touch** before each long touch. On a three-level lamp, make one long touch at each of the three levels. On Comp, make one long touch at its powered level.
3. Press **Mark Next Test Touch** again, then make one short touch to turn the lamp OFF.
4. If a touch produces no action, press **Missed Test Touch** promptly so the sample history still contains the attempt. If the lamp is at the wrong level afterward, return to OFF and start a new cycle. Keep the incomplete cycle in the log.
5. Aim for ten cycles spaced through the day and two quiet windows between midnight and 5 a.m. Keep using the lamp normally between cycles. Note any intentional overnight use and the HA-driven state changes you know about. The session records qualifying edges at any time. Use the Home Assistant timestamps to select the quiet window during analysis.
6. When finished, turn the session off and keep the log with the `touch_test` and `touch_simple` entries. If practical, include a few explicitly annotated short touches that start at other ON levels.

Use the `RESULT` record to match crossing offset, configured minimum and effective gate. On a stepped gesture, its first sharp step and confirmation can have different offsets and times. Full waveform capture can still be enabled for cases that need continuous traces.
