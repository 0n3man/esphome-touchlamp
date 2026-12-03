"""Verify crossing diagnostics and the guided evidence workflow in the native engine."""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

native = Path(__file__).resolve().parent
runner = r'''
#include "generated_engine.cpp"
#include <cassert>

void feed(unsigned duration, unsigned relay, float raw = 2200) {
  low_level.state = relay & 1;
  high_level.state = relay & 2;
  power_switch.state = relay != 0;
  for (unsigned elapsed = 0; elapsed < duration; elapsed += 50) {
    clock_ms += 50;
    touch_sensor_obj.value = raw * 500;
    tick_simple();
  }
}

std::string find(const std::string &text) {
  for (const auto &entry : reference_logs)
    if (entry.find(text) != std::string::npos) return entry;
  return "";
}

unsigned count_prefix(const std::string &prefix) {
  return std::count_if(reference_logs.begin(), reference_logs.end(),
      [&](const std::string &entry) { return entry.find(prefix) == 0; });
}

void touch(unsigned relay, unsigned duration, float raw = 2380) {
  feed(duration, relay, raw);
  feed(700, relay);
}

int main(int argc, char **argv) {
  const std::string scenario = argv[1];
  const bool single = std::string(argv[2]) == "comp_room_lamp";
  bs_off_min_peak.state = 80;
  bs_on_min_peak.state = 70;
  feed(2500, 0);
  if (scenario == "direct") {
    touch(0, 500, 2020);
    const auto result = find("RESULT relay=0");
    assert(result.find("dir=-1") != std::string::npos);
    assert(result.find("path=direct first_delta=-180.0 crossing_delta=-180.0 gate=80.0 crossing_step=-180.0") != std::string::npos);
    assert(touch_power_action.calls == 1 && find("SESSION_START").empty());
    return 0;
  }
  if (scenario == "stepped") {
    touch_test_stepped_off.state = true;
    feed(250, 0, 2260);
    touch(0, 400, 2330);
    const auto result = find("RESULT relay=0");
    assert(result.find("path=stepped first_delta=60.0 crossing_delta=130.0 gate=80.0 crossing_step=70.0") != std::string::npos);
    assert(touch_power_action.calls == 1);
    return 0;
  }

  touch_test_session.state = true;
  feed(4500, 0);
  assert(count_prefix("SESSION_START") == 1);
  if (scenario == "quiet") {
    touch(0, 600, 2250);
    assert(find("delta=50.0").find("marked=0") != std::string::npos);
    assert(touch_power_action.calls == 0 && touch_long_action.calls == 0);
    const unsigned edges = count_prefix("EDGE ");
    touch_test_session.state = false;
    feed(100, 0);
    assert(count_prefix("SESSION_END") == 1);
    touch(0, 600, 2250);
    assert(edges >= 1 && count_prefix("EDGE ") == edges && count_prefix("ATTEMPT ") == 0);
    return 0;
  }
  touch_test_start_requested = true;
  feed(100, 0);
  assert(find("step=1 expected=short relay=0").size());
  if (scenario == "miss") {
    touch(0, 600, 2250);
    touch_test_miss_requested = true;
    feed(1100, 0);
    assert(find("MISS_BUFFER ").find("samples=80") != std::string::npos);
    assert(count_prefix("MISS_SAMPLE ") == 80);
    assert(find("raw=2250.00").find("MISS_SAMPLE") == 0);
    assert(touch_power_action.calls == 0 && touch_long_action.calls == 0);
    touch_test_start_requested = true;
    feed(13000, 0);
    assert(count_prefix("ATTEMPT_TIMEOUT ") == 1);
    return 0;
  }

  touch(0, 600);
  const unsigned levels[] = {2, 3, 1};
  for (unsigned index = 0; index < (single ? 1U : 3U); ++index) {
    const unsigned level = single ? 1 : levels[index];
    feed(1500, level);
    touch_test_next_requested = true;
    feed(100, level);
    touch(level, 1400);
  }
  const unsigned last = single ? 1 : 2;
  feed(1500, last);
  touch_test_next_requested = true;
  feed(100, last);
  touch(last, 600);
  const auto cycle = find("CYCLE_END");
  assert(cycle.find(single ? "matches=3 attempts=3 on_mask=2" : "matches=5 attempts=5 on_mask=14") != std::string::npos);
  assert(touch_power_action.calls == 2 && touch_long_action.calls == (single ? 1 : 3));
  assert(bs_off_min_peak.state == 80 && bs_on_min_peak.state == 70);
}
'''

with TemporaryDirectory(prefix="touch-guided-") as directory:
    work = Path(directory)
    (work / "runner.cpp").write_text(runner)
    for lamp in ("master_bedroom_lamp", "comp_room_lamp"):
        subprocess.run([sys.executable, native / "build_harness.py", lamp,
                        "--simple-detector", "--capture-reference-logs"], check=True)
        (work / "generated_engine.cpp").write_bytes((native / "generated_engine.cpp").read_bytes())
        binary = work / "detector"
        subprocess.run(["g++", "-std=c++17", "-O2", work / "runner.cpp", "-o", binary], check=True)
        cases = ("direct", "stepped", "miss", "quiet", "cycle") if lamp == "master_bedroom_lamp" else ("cycle",)
        for case in cases:
            subprocess.run([binary, case, lamp], check=True)
            print(f"PASS {lamp} {case}", flush=True)
