# Project status

- **Current firmware candidate:** `simple-detector-1.2.8-master-trial`, source `8e477f49cd08f79b2202625edd5c03f4fa22dc75`. Simple Engine is the default. The Original Engine remains an opt-in fallback.
- **Verified:** 355 baseline checks with one expected Comp persistence skip, supplemental native advisory and waveform checks, and configuration and compilation for BS, MS, Master and Comp with ESPHome 2026.8.1. [Implementation report](docs/releases/1.2.8/IMPLEMENTATION_REPORT.md).
- **Recovery after a VM rebuild:** clone `main`, follow [README.md](README.md), then activate the native virtual environment and run `./run_regression.sh`. Set up the separate ESPHome environment and use the dummy secrets template to validate and compile. Restore deployment credentials from your private backup for any later installation.
- **Next field work:** continue ordinary use on the Simple Engine. Capture annotated misses and observe the advisory fields. See [TASKS.md](TASKS.md).
