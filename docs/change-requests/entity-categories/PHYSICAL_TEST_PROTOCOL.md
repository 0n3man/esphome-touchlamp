# Home Assistant entity categories check

After an authorized firmware installation, open the lamp's ESPHome device page in Home Assistant and verify the entity groups.

| Diagnostics | Configuration |
| --- | --- |
| Calibration Experiment Diagnostics | touch disabled |
| Dump Touch History (v38) | Touch Double Tap Required To Turn On |
| Touch Diagnostic Trace | Touch Power ON Enabled |
| Touch Test - Hand Contact | |

Check that the existing entities retain their names and automations. Leave thresholds and saved settings as they were. Try normal local touch operation, and check that the hand marker or history dump still generates its diagnostic log when explicitly used. If an existing device still shows an old category, record its Home Assistant version and the entity name.
