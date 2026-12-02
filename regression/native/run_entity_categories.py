"""Verify Home Assistant categories for the shared controls and each lamp."""
import argparse
from pathlib import Path

import yaml

parser = argparse.ArgumentParser()
parser.add_argument("--baseline", action="store_true")
args = parser.parse_args()
root = Path(__file__).resolve().parents[2]
shared = yaml.safe_load((root / "packages/touch_engine_adaptive.yaml").read_text())
expected = {
    "touch_experiment_enabled": "diagnostic",
    "bs_dump_touch_history": "diagnostic",
    "bs_touch_diagnostics": "diagnostic",
    "bs_hand_contact": "diagnostic",
    "touch_double_tap_required": "config",
    "touch_power_on_enabled": "config",
    "touch_disabled": "config",
    "touch_test_stepped_off": "config",
    "touch_original_engine": "config",
}
baseline_categories = {"touch_test_stepped_off": "diagnostic", "touch_original_engine": "diagnostic"}
shared_entities = shared["switch"] + shared["button"]
for lamp in ("bs_lamp", "ms_side_touch_lamp", "master_bedroom_lamp", "comp_room_lamp"):
    config = yaml.load((root / f"{lamp}.yaml").read_text(), Loader=yaml.BaseLoader)
    entities = shared_entities + config["switch"]
    for entity_id, category in expected.items():
        entity, = [item for item in entities if item.get("id") == entity_id]
        wanted = baseline_categories.get(entity_id) if args.baseline else category
        assert entity.get("entity_category") == wanted, (lamp, entity_id)
    print(f"PASS {lamp} {len(expected)} entity categories")
