"""Reproduce and verify Master's short/long boundary using the real lambda."""
import argparse
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

parser = argparse.ArgumentParser()
parser.add_argument("--baseline", action="store_true")
args = parser.parse_args()
native = Path(__file__).resolve().parent
subprocess.run([sys.executable, native / "build_harness.py", "master_bedroom_lamp",
                "--simple-detector"], check=True)
with TemporaryDirectory(prefix="touch-master-cutoff-") as directory:
    detector = Path(directory) / "detector"
    subprocess.run(["g++", "-std=c++17", "-O2", native / "simple_detector_tests.cpp",
                    "-o", detector], check=True)
    for relay in (0, 2):
        for duration in (950, 1000, 1050, 1100, 1250):
            frames = (f"50 {relay} 2200\n" * 40 +
                      f"50 {relay} 2450\n" * (duration // 50) +
                      f"50 {relay} 2200\n" * 14)
            result = subprocess.run([detector, "replay"], input=frames, text=True,
                                    capture_output=True, check=True)
            expected = "short" if duration < (1100 if args.baseline else 1000) else "long"
            actions = [line.split()[1] for line in result.stdout.splitlines()]
            assert actions == [expected], (relay, duration, actions, expected)
            print(f"PASS relay={relay} duration={duration}ms action={expected}")
print("10 checks passed")
