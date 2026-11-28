Incremental update based directly on touch_lamp_calibration_persistence.zip.

- Reset reason: copied the existing MS on_boot diagnostic and compiler include to BS, master, and computer-room YAML; MS remains unchanged.
- Persistence: after 24 hours and stable OFF for 10 minutes, permit one snapshot if at least one ON brightness offset was verified during the current boot.
- Unvisited levels retain previously stored offsets only when the stored OFF anchor is within 35 units; otherwise they are stored as unavailable (99999).
- Still at most one snapshot per boot, only when the paired snapshot changes by at least 20 units or the previous anchor is invalid.
- All touch classification and calibration routines outside the snapshot logic are unchanged.

IMPORTANT: No ESPHome compilation or physical power-cycle test has been performed.
