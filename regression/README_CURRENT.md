# Regression suite restored for current release

Recovered from `touch_lamp_reconciled_release(1).zip`. Only the regression directory was imported. The `regression/reference/` YAML and engine were updated to match the current release root, so tests exercise the packaged firmware rather than the older historical reference.

The native harness was updated solely to declare `touch_persisted_off_anchor`, a persisted global introduced after the original suite. No production firmware files were changed during this test integration.

Run from release root:

    python -m pytest -q regression/tests/test_package.py
    (cd regression && python native/run_behavior.py)

Verified on 2026-11-23: 29/29 static tests and 196/196 native behavioral cases passed.

Limitations: The tests do not validate actual ESPHome compilation, NVS flash commits, hardware power cycles, or the initial-learning persistence scheduling. The native harness is a simulation, not a full ESPHome runtime.
