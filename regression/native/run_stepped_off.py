"""Verify the opt-in OFF rise with the shipping detector and waveform clips."""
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
parser.add_argument("--master", type=Path)
parser.add_argument("--latest-master", type=Path)
parser.add_argument("--bs", nargs="*", type=Path, default=[])
args = parser.parse_args()
package = yaml.safe_load((native.parent / "reference/packages/touch_engine_adaptive.yaml").read_text())
switch = next(item for item in package["switch"] if item["id"] == "touch_test_stepped_off")
assert switch["restore_mode"] == "RESTORE_DEFAULT_OFF"
print("PASS stepped OFF override restores with OFF as the first-use default")
count = 1

runner = r'''
#include "generated_engine.cpp"
#include <cassert>

void feed(unsigned elapsed, unsigned relay, float raw) {
  clock_ms += elapsed;
  low_level.state = (relay & 1) != 0;
  high_level.state = (relay & 2) != 0;
  touch_sensor_obj.value = raw * 500;
  tick();
  tick_simple();
}

void steady(unsigned duration, unsigned relay, float raw) {
  for (unsigned elapsed = 0; elapsed < duration; elapsed += 50) feed(50, relay, raw);
}

int main(int argc, char **argv) {
  bs_off_min_peak.state = std::atof(argv[2]);
  bs_on_min_peak.state = 80;
  touch_test_stepped_off.state = std::atoi(argv[3]) != 0;
  if (std::string(argv[1]) == "replay") {
    unsigned elapsed, relay;
    float raw;
    while (scanf("%u %u %f", &elapsed, &relay, &raw) == 3) {
      const int power = touch_power_action.calls, long_press = touch_long_action.calls;
      feed(elapsed, relay, raw);
      if (power != touch_power_action.calls) printf("%u short\n", clock_ms);
      if (long_press != touch_long_action.calls) printf("%u long\n", clock_ms);
    }
    return 0;
  }

  const std::string scenario = argv[1];
  const unsigned level = scenario == "on" ? 1 : 0;
  const float sign = scenario == "negative" ? -1.0f : 1.0f;
  steady(2000, level, 2070);
  steady(scenario == "expired" ? 450 : 250, level, 2070 + sign * 60);
  if (scenario == "inhibit") touch_power_on_enabled.state = false;
  if (scenario == "disable") touch_test_stepped_off.state = false;
  const unsigned next_level = scenario == "relay" ? 2 : level;
  steady(650, next_level, 2070 + sign * (scenario == "reversal" ? 35 : 105));
  steady(650, next_level, 2070);
  const bool expected = scenario == "positive" || scenario == "negative";
  assert(stepped_confirmations == static_cast<unsigned>(expected));
  if (expected) assert(touch_power_action.calls == 1 && touch_long_action.calls == 0);
  if (scenario == "inhibit" || scenario == "relay")
    assert(!touch_power_action.calls && !touch_long_action.calls);
}
'''
sample_pattern = re.compile(
    r"S capture=(\d+) n=(\d+) t=(\d+) relay=(\d+) hand=\d+ raw=([-\d.]+)"
)
end_pattern = re.compile(r"END capture=(\d+) .* samples=(\d+)")


def replay(binary, frames, threshold):
    outputs = []
    for enabled in ("0", "1"):
        result = subprocess.run([binary, "replay", str(threshold), enabled],
                                input=frames, capture_output=True, text=True, check=True)
        outputs.append(result.stdout.splitlines())
    return outputs


def clips(path, device):
    samples, ends = defaultdict(list), {}
    for line in path.read_text().splitlines():
        if f"{device}:" not in line:
            continue
        if match := sample_pattern.search(line):
            capture, seq, time, relay, raw = match.groups()
            samples[int(capture)].append((int(seq), int(time), relay, raw))
        if match := end_pattern.search(line):
            ends[int(match[1])] = int(match[2])
    for capture, rows in samples.items():
        if [row[0] for row in rows] != list(range(ends.get(capture, 0))):
            continue
        previous = rows[0][1] - 50
        frames = []
        for _, time, relay, raw in rows:
            frames.append(f"{time - previous} {relay} {raw}\n")
            previous = time
        yield capture, "".join(frames)


with TemporaryDirectory(prefix="touch-stepped-") as temp:
    work = Path(temp)
    for lamp, device, paths, threshold in (
        ("master_bedroom_lamp", "master-bed-touch-lamp", [args.master] if args.master else [], 90),
        ("bs_lamp", "bs-side-touch-lamp", args.bs, 120),
    ):
        subprocess.run([sys.executable, native / "build_harness.py", lamp, "--simple-detector"],
                       check=True)
        generated = (native / "generated_engine.cpp").read_text()
        prefix = """static unsigned stepped_confirmations = 0;
#define STEP_LOG(tag, format, ...) do { if (std::strcmp(format, "STEPPED_OFF onset=%lu dir=%d origin=%.1f delta=%.1f") == 0) ++stepped_confirmations; } while (0)
"""
        generated = generated.replace("void tick_simple() {", prefix + "void tick_simple() {")
        start = generated.index("void tick_simple() {")
        generated = generated[:start] + generated[start:].replace("ESP_LOGI(", "STEP_LOG(")
        (work / "generated_engine.cpp").write_text(generated)
        (work / "runner.cpp").write_text(runner)
        binary = work / "detector"
        subprocess.run(["g++", "-std=c++17", "-O2", work / "runner.cpp", "-o", binary], check=True)
        previous_timing = None
        previous_source = generated
        if lamp == "master_bedroom_lamp" and "onset = edge_at;" in generated:
            previous_source = generated.replace("onset = edge_at;", "onset = sharp ? now : edge_at;")
            previous_timing = work / "detector-previous-timing"
            (work / "generated_engine.cpp").write_text(previous_source)
            subprocess.run(["g++", "-std=c++17", "-O2", work / "runner.cpp",
                            "-o", previous_timing], check=True)
        for scenario in ("positive", "negative", "on", "expired", "relay", "inhibit", "disable", "reversal"):
            subprocess.run([binary, scenario, "90", "1"], check=True)
            print("PASS", lamp, scenario, flush=True)
            count += 1
        for path in paths:
            records = list(clips(path, device))
            assert records, path
            if lamp == "master":
                assert 4669522 in dict(records), path
            for capture, frames in records:
                outputs = replay(binary, frames, threshold)
                print("FIELD", lamp, capture, outputs, flush=True)
                if lamp == "bs_lamp":
                    assert outputs[0] == outputs[1], capture
                    count += 1
                elif capture == 4669522:
                    current_cutoff = "const uint32_t short_limit = double_tap ? 1200U : (uint32_t) 1000;"
                    if current_cutoff in generated:
                        if previous_timing:
                            assert outputs == [
                                ["7501 short", "12002 long"],
                                ["3302 long", "7501 long", "12002 long", "17551 long"],
                            ], outputs
                            count += 1
                            outputs = replay(previous_timing, frames, threshold)
                            print("FIELD", lamp, capture, "previous timing", outputs, flush=True)
                        assert outputs == [
                            ["7501 short", "12002 long"],
                            ["3302 short", "7501 short", "12002 long", "17551 long"],
                        ], outputs
                        print("PASS Master field actions at the 1000 ms cutoff")
                        count += 1
                        # Retain the original field assertion at its original cutoff.
                        historical = work / "detector-1100"
                        (work / "generated_engine.cpp").write_text(
                            previous_source.replace(current_cutoff, current_cutoff.replace("1000;", "1100;"))
                        )
                        subprocess.run(["g++", "-std=c++17", "-O2", work / "runner.cpp",
                                        "-o", historical], check=True)
                        outputs = replay(historical, frames, threshold)
                        print("FIELD", lamp, capture, "historical 1100 ms cutoff", outputs, flush=True)
                    assert [len(out) for out in outputs] == [2, 4], outputs
                    assert all(line.endswith(" short") for out in outputs for line in out), outputs
                    count += 1
        if lamp == "master_bedroom_lamp" and args.latest_master:
            records = list(clips(args.latest_master, device))
            assert len(records) == 11, len(records)
            assert previous_timing is not None
            for capture, frames in records:
                current = replay(binary, frames, 80)
                previous = replay(previous_timing, frames, 80)
                print("LATEST MASTER", capture, "previous", previous, "current", current, flush=True)
                assert current[0] == previous[0], (capture, previous, current)
                if capture == 216332:
                    # Stepped OFF was off in this clip. Test the alternative setting too.
                    assert previous[1] == ["3150 short", "6351 short", "10806 long", "14759 long"]
                    assert current[1] == ["3150 short", "6351 long", "10806 long", "14759 long"]
                elif capture == 288599:
                    # The live detector accepted this at exactly 300 ms. The replay falls
                    # just below that boundary with the previous onset timestamp.
                    assert previous[1] == ["2749 short", "5954 short", "14607 long", "17756 long"]
                    assert current[1] == [
                        "2749 short", "5954 short", "11206 short", "14607 long", "17756 long",
                    ]
                else:
                    assert current[1] == previous[1], (capture, previous, current)
                count += 1
print(f"{count} checks passed")
