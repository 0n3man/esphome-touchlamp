"""Test the experimental control path and optionally replay complete BS clips."""
import argparse
from collections import defaultdict
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

import yaml

native = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("--field", nargs="+", type=Path, default=[])
args = parser.parse_args()
lamps = ["bs_lamp", "ms_side_touch_lamp", "master_bedroom_lamp", "comp_room_lamp"]
sample_pattern = re.compile(
    r"S capture=(\d+) n=(\d+) t=(\d+) relay=(\d+) hand=\d+ raw=([-\d.]+)"
)
end_pattern = re.compile(r"END capture=(\d+) .* samples=(\d+)")
known_controls = {2904496, 51582, 81892, 106502}
known_touches = {
    1250545: ["short"], 1144044: ["long", "long"], 1036721: [],
    2816853: ["long"], 2844710: ["long"], 1316072: ["short"],
}
package = yaml.safe_load((native.parent / "reference/packages/touch_engine_adaptive.yaml").read_text())
selector = next(item for item in package["switch"] if item["id"] == "touch_original_engine")
assert selector["restore_mode"] == "RESTORE_DEFAULT_OFF"
assert selector["name"] == "Touch Test - Original Engine"
print("PASS original-engine override restores with OFF as the first-use default")
count = 1
with TemporaryDirectory(prefix="touch-simple-") as directory:
    binary = Path(directory) / "detector"
    for lamp in lamps:
        subprocess.run([sys.executable, native / "build_harness.py", lamp, "--simple-detector"],
                       check=True)
        subprocess.run(["g++", "-std=c++17", "-O2", native / "simple_detector_tests.cpp",
                        "-o", binary], check=True)
        for scenario in ("positive", "negative", "drift", "relay", "restart", "disable",
                         "away", "double", "long", "overlong", "rebound", "toggle"):
            subprocess.run([binary, scenario], check=True)
            print("PASS", lamp, scenario, flush=True)
            count += 1
        if lamp != "bs_lamp":
            continue
        for path in args.field:
            clips = defaultdict(list)
            ends = {}
            for line in path.read_text().splitlines():
                if "bs-side-touch-lamp:" not in line:
                    continue
                if match := sample_pattern.search(line):
                    capture, index, time, relay, raw = match.groups()
                    clips[int(capture)].append((int(index), int(time), relay, raw))
                if match := end_pattern.search(line):
                    ends[int(match[1])] = int(match[2])
            for capture, samples in clips.items():
                if capture not in ends or [sample[0] for sample in samples] != list(range(ends[capture])):
                    print("INCOMPLETE", path.name, capture)
                    continue
                previous_time = samples[0][1] - 50
                frames = []
                for _, time, relay, raw in samples:
                    frames.append(f"{time - previous_time} {relay} {raw}\n")
                    previous_time = time
                result = subprocess.run([binary, "replay"], input="".join(frames),
                                        capture_output=True, text=True, check=True)
                actions = [line.split()[1] for line in result.stdout.splitlines()]
                print("FIELD", path.name, capture, actions, flush=True)
                expectation = [] if capture in known_controls else known_touches.get(capture)
                if expectation is not None:
                    assert actions == expectation, (capture, expectation, actions)
                    count += 1
print(f"{count} checks passed")
