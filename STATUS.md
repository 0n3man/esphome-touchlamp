# Project status

- **Current firmware candidate:** `simple-detector-1.2.8-master-trial`, source `8e477f49cd08f79b2202625edd5c03f4fa22dc75`. Simple Engine is the default. The Original Engine remains an opt-in fallback.
- **Verified:** 355 baseline checks with one expected Comp persistence skip, supplemental native advisory and waveform checks, and configuration and compilation for BS, MS, Master and Comp with ESPHome 2026.8.1. [Implementation report](docs/releases/1.2.8/IMPLEMENTATION_REPORT.md).
- **Recovery after a VM rebuild:** clone `main`, follow [README.md](README.md), then activate the native virtual environment and run `./run_regression.sh`. Set up the separate ESPHome environment and use the dummy secrets template to validate and compile. Restore deployment credentials from your private backup for any later installation.
- **Next field work:** continue ordinary use on the Simple Engine. Capture annotated misses and observe the advisory fields. See [TASKS.md](TASKS.md).

## Reproducible full release regressions

- The original wrapper ran 355 baseline checks. The 1.2.8 release also ran 208 supplemental checks through separate commands. All runners are tracked.
- Added `./run_regression.sh --full` and five allowlisted waveform fixtures. The fixtures retain complete clips and their relative sample timing. The raw source logs include private IP addresses. The fixture export excludes them and all surrounding log metadata.
- Verified `./run_regression.sh --full`: all 563 checks passed across 17 suites, with the expected Comp persistence skip. Native field actions matched the 1.2.8 runs. Local results are under `regression/fresh-results/20261201T014832Z-LC7zgq/`. Firmware and the production tag are unchanged. Next regression run: `./run_regression.sh --full`.
