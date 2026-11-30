# Implementation report — Simple Engine peak recommendations

- Release version `simple-detector-1.2.8-master-trial`
- Source commit `8e477f49cd08f79b2202625edd5c03f4fa22dc75`
- Baseline `simple-detector-1.2.7-master-trial`, commit `7b2aa908a173fd6a592a67293afa15abe52648c1`
- Shared package SHA-256 `7b3c3848ae7d6619656a07cde53845bf4189f70a694932329eed7a8e86201abe`

## Changes implemented

The existing Recommended Touch OFF Peak Minimum and Recommended Touch ON Peak Minimum sensors now publish advice built from Simple Engine observations when that engine is in use. The observer keeps up to 64 accepted and 64 qualifying rejected peaks per relay state. It records completed, duration-valid accepted gestures and passively watches sharp, below-threshold excursions that return close to their starting level. OFF advice uses short gestures and excludes power-on inhibition. OFF and ON observations do not change action detection or either slider.

A usable recommendation needs 20 accepted and five qualifying rejected observations in each state covered by the recommendation. OFF uses its own state. ON uses all three levels on a three-level lamp and the single ON level on Comp. Calculations run in idle on a 30-minute interval. The algorithm rounds up from the larger of 40 and the greatest rejected peak plus 15. The result must fit below the conservative accepted-peak bound, which uses 75% of the smaller of the lower-tail accepted peak and the weakest accepted peak plus ten. It uses the existing OFF and ON slider increments and maxima.

The Original Engine retains its own history and recommendation algorithm. Switching engines changes which history is shown. The histories are retained in RAM during the session. All four lamp-specific YAMLs match the preceding release.

## Deviations from the requested design

None. The feature populates the existing diagnostic fields and leaves the actual thresholds under user control.

## Verification

- The baseline native fixture reproduced the lack of Simple Engine recommendation publications.
- Six targeted native cases passed. Master produced recommendations with sufficient separated peaks and left fields unavailable with incomplete data, short rejected pulses, or overlapping peaks. Comp produced advice using its single ON level. The fixtures checked action counts and actual slider settings.

- The original serial regression wrapper exited 0 with 355 checks and the expected Comp persistence skip. This includes the Original Engine advisory regression. Fresh log directory `regression/fresh-results/20261130T181647Z-Nxx8zz/`.
- Supplemental suites passed for Master cutoff (10), OFF gate diagnostics (2), persistence status (2), stepped OFF (75), simple detector with field fixtures (59), waveform capture (5), reference correction (13), first visit (15), and OFF follow-through (10). The prior Master latest-capture replay contributes 11 extra checks. Its initial invocation found 20 complete clips in the appended log. The rerun used the original 11-clip prefix and preserved the existing fixture assertions. Both runs and the prefix hash are included.
- ESPHome 2026.8.1 configuration and compilation exited 0 for BS, Comp, Master and MS, with the existing build-flags deprecation warning. Staged source hashes match the release sources. No physical lamp was deployed.

## Remaining limitations

The observer cannot identify whether a subthreshold signal came from a person or electrical noise. It requires a sharp onset, a qualifying duration, and a return toward the starting level. Very short misses and low-amplitude pulses may provide no evidence. The advisory can remain unavailable if there are too few qualifying misses or if rejected and accepted peaks overlap. Histories clear at reboot. Real recommendation availability with normal household use remains unverified.

## Recommended physical tests

Leave the actual sliders fixed. Use the lamp in Simple mode across all its brightness states and compare its normal gestures to the preceding release. Observe the recommendation fields periodically after the first 30 minutes. Enable touch diagnostics if you want the per-level counts in the log. Verify that a published recommendation leaves both actual peak sliders as set. See the included physical test protocol.
