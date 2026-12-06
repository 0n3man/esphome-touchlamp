# Engineering changes and release records

Each directory retains the original implementation report and physical test protocol when one shipped. Use these records to understand what changed and what was verified. See the [current handoff](../../HANDOFF.md) for active development.

## Change requests

- [ECR-001 calibration reference correction](ECR-001-calibration-reference-correction.md)

## Published release records

| Version | Scope | Implementation | Physical testing |
| --- | --- | --- | --- |
| ECR-001 | Calibration reference correction | [Report](ecr-001/IMPLEMENTATION_REPORT.md) | — |
| First-visit 1.0.0 | First ON calibration window and gesture timing | [Report](first-visit/IMPLEMENTATION_REPORT.md) | — |
| Waveform 1.0.0 | Opt-in waveform capture | [Report](waveform/IMPLEMENTATION_REPORT.md) | [Protocol](waveform/PHYSICAL_TEST_PROTOCOL.md) |
| Simple Detector 1.0.0 | Experimental Simple Engine | [Report](simple/IMPLEMENTATION_REPORT.md) | [Protocol](simple/PHYSICAL_TEST_PROTOCOL.md) |
| Simple Detector 1.1.0 | Simple Engine made the default | [Report](simple-default/IMPLEMENTATION_REPORT.md) | [Protocol](simple-default/PHYSICAL_TEST_PROTOCOL.md) |
| 1.2.0 | Master stepped OFF trial | [Report](master-stepped-off/IMPLEMENTATION_REPORT.md) | [Protocol](master-stepped-off/PHYSICAL_TEST_PROTOCOL.md) |
| 1.2.1 | Original Engine calibration save status | [Report](persistence-status/IMPLEMENTATION_REPORT.md) | [Protocol](persistence-status/PHYSICAL_TEST_PROTOCOL.md) |
| 1.2.2 | Persistent engine selector | [Report](persistent-selector/IMPLEMENTATION_REPORT.md) | [Protocol](persistent-selector/PHYSICAL_TEST_PROTOCOL.md) |
| 1.2.3 | Persistent Stepped OFF Rise switch | [Report](persistent-trial/IMPLEMENTATION_REPORT.md) | [Protocol](persistent-trial/PHYSICAL_TEST_PROTOCOL.md) |
| 1.2.4 | Live OFF gate diagnostics | [Report](off-gate/IMPLEMENTATION_REPORT.md) | [Protocol](off-gate/PHYSICAL_TEST_PROTOCOL.md) |
| 1.2.5 | Slower second-step confirmation | [Report](follow-through/IMPLEMENTATION_REPORT.md) | [Protocol](follow-through/PHYSICAL_TEST_PROTOCOL.md) |
| 1.2.6 | Master Arduino and 1,000 ms cutoff | [Report](master-arduino/IMPLEMENTATION_REPORT.md) | [Protocol](master-arduino/PHYSICAL_TEST_PROTOCOL.md) |
| 1.2.7 | Timing from the first stepped OFF edge | [Report](first-edge/IMPLEMENTATION_REPORT.md) | [Protocol](first-edge/PHYSICAL_TEST_PROTOCOL.md) |
| 1.2.8 | Simple Engine peak recommendations | [Report](simple-advisory/IMPLEMENTATION_REPORT.md) | [Protocol](simple-advisory/PHYSICAL_TEST_PROTOCOL.md) |
| 1.2.9 | Pause adaptive processing in Simple mode | [Report](engine-isolation/IMPLEMENTATION_REPORT.md) | [Protocol](engine-isolation/PHYSICAL_TEST_PROTOCOL.md) |
| 1.2.10 | Home Assistant entity categories | [Report](entity-categories/IMPLEMENTATION_REPORT.md) | [Protocol](entity-categories/PHYSICAL_TEST_PROTOCOL.md) |
| 1.2.11 | Move engine selectors into Configuration | [Report](selector-categories/IMPLEMENTATION_REPORT.md) | [Protocol](selector-categories/PHYSICAL_TEST_PROTOCOL.md) |
| 1.2.12 | Move Touch Power ON Enabled into Controls | [Report](power-control/IMPLEMENTATION_REPORT.md) | [Protocol](power-control/PHYSICAL_TEST_PROTOCOL.md) |
| 1.2.13 | Web-only Wi-Fi signal strength | [Report](wifi-signal/IMPLEMENTATION_REPORT.md) | [Protocol](wifi-signal/PHYSICAL_TEST_PROTOCOL.md) |
| 1.2.14 | Guided touch threshold evidence | [Report](guided-touch/IMPLEMENTATION_REPORT.md) | [Protocol](guided-touch/PHYSICAL_TEST_PROTOCOL.md) |
| 1.2.15 | Web display for rejected peak progress | [Report](advisory-progress/IMPLEMENTATION_REPORT.md) | [Protocol](advisory-progress/PHYSICAL_TEST_PROTOCOL.md) |
| 1.2.16 | Web display for accepted peak progress | [Report](accepted-progress/IMPLEMENTATION_REPORT.md) | [Protocol](accepted-progress/PHYSICAL_TEST_PROTOCOL.md) |
| 1.2.17 | Quiet-time fallback for peak advice | [Report](quiet-time/IMPLEMENTATION_REPORT.md) | [Protocol](quiet-time/PHYSICAL_TEST_PROTOCOL.md) |

ECR-001 and First-visit shipped without a separate physical test protocol. Their implementation reports include the available physical validation notes.
