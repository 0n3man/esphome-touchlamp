Incremental persistence scheduling update, based on touch_lamp_calibration_persistence_incremental(1).zip.

- First verified OFF baseline: queue an initial snapshot once OFF has been stable 10 minutes.
- Each first verified ON brightness level: queue a snapshot when next safely OFF and stable; preserve previously stored compatible offsets.
- Existing levels: only queue meaningful (20-unit) routine changes after 24 hours uptime, at most once per boot.
- No change to touch classification, signal processing, Bluetooth proxy, or individual lamp YAML.
- ESPHome preferences batches physical flash writes; SNAPSHOT_QUEUED does not prove a physical flash commit.
- IMPORTANT: the 24-hour routine gate is uptime-based, not a persisted rolling wall-clock interval across reboots.
- IMPORTANT: initial OFF-only snapshots are now permitted.
- Hardware flash and power-cycle tests are still required.
