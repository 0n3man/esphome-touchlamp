"""Run ECR-001 regressions serially against the synchronized reference package."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

parser = argparse.ArgumentParser()
parser.add_argument("--baseline", action="store_true")
args = parser.parse_args()
native = Path(__file__).resolve().parent
os.environ.pop("TOUCH_CANDIDATE", None)

cases = [
    ("bs_lamp", "baseline", 2, 2518.6, 2411.2, 2399.8),
    ("ms_side_touch_lamp", "baseline", 2, 2490.4, 2121.2, 2103.9),
    ("ms_side_touch_lamp", "trusted_baseline", 2, 2490.4, 2436.4, 2103.9),
] if args.baseline else [
    ("bs_lamp", "established", 2, 2518.6, 2411.2, 2399.8),
    ("ms_side_touch_lamp", "established", 2, 2490.4, 2121.2, 2103.9),
    ("bs_lamp", "established", 2, 2370.5, 2466.6, 2466.6),
    ("bs_lamp", "paired", 1, 2400, 2160, 2160),
    ("master_bedroom_lamp", "paired", 3, 2400, 2600, 2600),
    ("master_bedroom_lamp", "paired", 3, 2400, 2150, 2150),
    ("comp_room_lamp", "paired", 1, 2400, 2600, 2600),
    ("ms_side_touch_lamp", "marked", 2, 2490, 2120, 2104),
    ("ms_side_touch_lamp", "unstable", 2, 2490, 2120, 2104),
    ("ms_side_touch_lamp", "trusted_transient", 2, 2490.4, 2436.4, 2103.9),
    ("bs_lamp", "transient", 2, 2490, 2100, 2650),
    ("comp_room_lamp", "wait_release", 1, 2300, 0, 0),
    ("bs_lamp", "persist", 2, 2400, 2600, 2600),
]
with TemporaryDirectory(prefix="touch-reference-") as temporary:
    binary = Path(temporary) / "reference_test"
    active_lamp = None
    for lamp, *case in cases:
        if lamp != active_lamp:
            subprocess.run([sys.executable, native / "build_harness.py", lamp,
                            "--capture-reference-logs"], check=True)
            subprocess.run(["g++", "-std=c++17", "-O2", "-DTOUCH_RAW_SCALE=500",
                            native / "reference_correction_tests.cpp", "-o", binary], check=True)
            active_lamp = lamp
        subprocess.run([binary, *map(str, case)], check=True)
        print("PASS", lamp, *case, flush=True)
print(f"{len(cases)}/{len(cases)} passed")
