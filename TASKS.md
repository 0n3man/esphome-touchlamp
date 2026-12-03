# Current tasks

The 1.2.13 firmware in Git tag `v1.0.1` passed the full regression suite and all four ESPHome builds. The Simple Engine is the active development target.

- Collect normal-use feedback on Master, BS, MS, and Comp. For reproducible misses, capture the waveform, starting relay state, live switches, and approximate time.
- Observe the read-only OFF and ON peak recommendations under normal Simple Engine use. Count and separation requirements are in [HANDOFF.md](HANDOFF.md).
- Open a specific change request before adjusting gesture behavior, calibration policy, or per-lamp wiring and integration. Keep the Original Engine available as the fallback.

The calibration correction named ECR-001 is complete. See [its archived request](docs/change-requests/ECR-001-calibration-reference-correction.md) for historical scope.
