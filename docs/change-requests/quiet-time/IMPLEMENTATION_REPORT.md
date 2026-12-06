# Implementation report — Quiet-time peak advice

- Release version `simple-detector-1.2.17-quiet-time`
- Firmware source commit `bf62d8393d52aa7fc79316e03852414f70f263f8`
- Previous firmware release `simple-detector-1.2.16-accepted-progress`
- Shared package SHA-256 `0c4f8ae0ce416c76ca3d5c2eb987c4d00bcb70fdd0bf2032fe2d9f825f1383aa`

## Changes implemented

Each Simple Engine state still requires 20 accepted gestures. The adviser can now also qualify a state after four cumulative hours of measured idle time if it has fewer than five qualifying rejects. It tracks the magnitude of idle excursions relative to the detector's local baseline. Brief below-threshold excursions that fail the reject duration test can contribute to that bound. The adviser preserves the existing minimum margin above measured noise and below weak accepted touches. A shared ON recommendation still requires evidence at every installed powered level.

**Touch Peak Active Time Remaining** shows minutes per state on the internal ESPHome web page, including OFF. Comp shows one ON level. Minutes accumulate across visits. The display reaches zero after either the idle-time target or the reject target. Time excludes relay settling, recognized touch activity, pending candidates, disabled detection, and sampling gaps over 250 ms. With touch power-on disabled, OFF time pauses. Opt-in advisory logs include idle minutes and the largest observed idle excursion.

The existing recommendation cadence, slider settings, Original Engine, gesture actions, relay scripts, and all lamp-specific YAMLs are unchanged.

## Deviations from the requested design

The implementation counts qualified idle time independent of the wall clock, so overnight observation is guidance rather than a prerequisite. This works on every lamp and without Home Assistant time synchronization.

## Verification

The previous release reproduced the issue with 20 accepted touches and over four idle hours at each state. The zero-reject recommendation assertion failed as expected. Seven targeted cases passed on the candidate, covering quiet Master and Comp lamps, separate per-level time, accumulation across visits, insufficient touches, measured noise overlap, disabled time and missed ticks, mixed qualifying evidence, and later refinement. See the retained baseline and targeted commands, exit codes, and output in `regression/quiet-time-results/`.

The full native wrapper exited 0 with all 577 checks passing across 20 suites and the expected Comp single-level persistence skip. The production, regression reference, and staged shared package matched byte for byte. All four production YAMLs matched their references and their previous release versions.

ESPHome 2026.8.1 configuration validation and compilation exited 0 for BS, Comp, Master, and MS. All four expanded configurations confirmed that the three diagnostic sensors are internal, visible on the ESPHome web page, and refresh every five seconds. The archive includes the full per-suite evidence and the ESPHome commands, output, exit codes, and source hashes.

## Remaining limitations

Idle time and sample history are held in RAM and reset on reboot. The maximum idle excursion observed since boot stays in the noise bound after the idle target is reached. A noisy interval can therefore keep a value unavailable even if subsequent conditions improve. Touches the firmware misidentifies can still affect advisory data. A completed timer cannot establish reliable separation by itself. No physical firmware was deployed or verified.

## Recommended physical tests

Record existing sliders and let a quiet level with few or zero rejects accumulate idle time across ordinary use and an overnight period. Check that other levels retain their time. Collect enough accepted touches at each level, then inspect the recommendations after an idle check. Compare normal-use response and false actions one slider at a time. See the accompanying protocol.
