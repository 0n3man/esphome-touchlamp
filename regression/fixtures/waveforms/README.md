# Waveform replay fixtures

These excerpts reproduce the BS and Master field replays from the 1.2.8 verification. Use `./run_regression.sh --full` from the repository root to run the replays alongside the other checks.

| Fixture | Complete captures | Samples | Use |
| --- | ---: | ---: | --- |
| `bs-waveform-a.txt` | 18 | 5,979 | Simple Engine and stepped OFF comparisons |
| `bs-waveform-b.txt` | 13 | 5,200 | Simple Engine and stepped OFF comparisons |
| `bs-simple.txt` | 24 | 9,600 | Stepped OFF comparisons |
| `master-stepped.txt` | 31 | 12,006 | Historical stepped OFF comparisons |
| `master-arduino.txt` | 11 | 4,401 | The original Arduino capture set, before later testing was appended |

Each fixture retains the device label used by the runner, the capture identifier, the sample order, the elapsed milliseconds from the first sample, the relay state, and the raw reading. The end record supplies the expected sample count. Capture identifiers are numeric device-uptime values used as fixture keys. The parser requires a hand marker field, so the fixture sets it to zero. The replays do not use it.

The excerpts omit wall-clock times, network addresses, Home Assistant messages, and all unrelated log lines. They use only complete captures with contiguous sample indexes and keep the original sample cadence and signal values.
