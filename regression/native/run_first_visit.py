"""Run first-visit calibration checks against the synchronized reference."""
import argparse
from itertools import product
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

parser = argparse.ArgumentParser()
mode = parser.add_mutually_exclusive_group()
mode.add_argument("--baseline", action="store_true")
mode.add_argument("--timing", action="store_true")
args = parser.parse_args()
native = Path(__file__).resolve().parent
os.environ.pop("TOUCH_CANDIDATE", None)
lamps = ["ms_side_touch_lamp"] if args.baseline else [
    "bs_lamp", "ms_side_touch_lamp", "master_bedroom_lamp", "comp_room_lamp",
]
if args.timing:
    lamps = ["bs_lamp", "ms_side_touch_lamp"]
    print("lamp\tinput_ms\tamplitude\tsign\trelay_age_ms\taction", flush=True)
passed = 0
with TemporaryDirectory(prefix="touch-first-visit-") as temp:
    binary = Path(temp) / "first_visit"
    for lamp in lamps:
        subprocess.run([sys.executable, native / "build_harness.py", lamp],
                       stdout=sys.stderr if args.timing else None, check=True)
        subprocess.run(["g++", "-std=c++17", "-O2", native / "first_visit_tests.cpp",
                        "-o", binary], check=True)
        if args.timing:
            for case in product((900, 950, 1000, 1050), (95, 200, 400), (1, -1), (2000, 65000)):
                result = subprocess.run([binary, "timing", *map(str, case)],
                                        capture_output=True, text=True, check=True)
                print(f"{lamp}\t{result.stdout.strip()}", flush=True)
            continue
        cases = [("spike", "1"), ("spike", "-1"), ("matching", "1")]
        if lamp != "comp_room_lamp":
            cases.append(("wide", "1"))
        for scenario, sign in cases:
            result = subprocess.run([binary, scenario, sign], check=False)
            expected = int(args.baseline and scenario != "matching")
            if result.returncode != expected:
                sys.exit(f"Unexpected exit {result.returncode} for {lamp} {scenario} {sign}")
            print("PASS", lamp, scenario, sign, f"observed exit={result.returncode}", flush=True)
            passed += 1
if not args.timing:
    print(f"{passed} checks passed")
