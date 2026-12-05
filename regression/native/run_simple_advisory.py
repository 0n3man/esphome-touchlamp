"""Verify the peak recommendations from the real Simple Engine lambda."""
import argparse
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

parser = argparse.ArgumentParser()
parser.add_argument("--baseline", action="store_true")
args = parser.parse_args()
native = Path(__file__).resolve().parent

runner = r'''
#include "generated_engine.cpp"
#include <cassert>

void feed(unsigned duration, unsigned relay, float raw) {
  low_level.state = relay & 1;
  high_level.state = relay & 2;
  power_switch.state = relay != 0;
  for (unsigned ms = 0; ms < duration; ms += 50) {
    clock_ms += 50;
    touch_sensor_obj.value = raw * 500;
    tick_simple();
  }
}

void pulse(unsigned relay, float peak, unsigned duration) {
  feed(duration, relay, 2200 + peak);
  feed(1000, relay, 2200);
}

int main(int argc, char **argv) {
  const std::string scenario = argv[1];
  const bool baseline = scenario == "baseline";
  const bool single = std::string(argv[2]) == "comp_room_lamp";
  bs_off_min_peak.state = bs_on_min_peak.state = 100;
  unsigned expected = 0;
  for (unsigned relay = 0; relay <= (single ? 1U : 3U); ++relay) {
    feed(2000, relay, 2200);
    if (!baseline && relay == 0) {
      assert(touch_rejected_progress == (single ? "OFF 0/5 | ON 0/5" :
          "OFF 0/5 | L1 0/5 | L2 0/5 | L3 0/5"));
      assert(touch_accepted_progress == (single ? "OFF 0/20 | ON 0/20" :
          "OFF 0/20 | L1 0/20 | L2 0/20 | L3 0/20"));
    }
    const unsigned accepted = scenario == "missing_level" && relay == 3 ? 19 : 20;
    for (unsigned i = 0; i < accepted; ++i) pulse(relay, scenario == "overlap" ? 101 : 160, 550);
    expected += accepted;
    const unsigned rejected = scenario == "missing_level_2_rejects" && relay == 2 ? 0 :
        scenario == "too_few" ? 4 : 5;
    for (unsigned i = 0; i < rejected; ++i)
      pulse(relay, scenario == "overlap" ? 72 : -60, scenario == "too_short" ? 250 : 550);
  }
  auto &off = touch_recommended_off_peak;
  auto &on = touch_recommended_on_peak;
  if (scenario == "enough") {
    assert(touch_rejected_progress == (single ? "OFF 5/5 | ON 5/5" :
        "OFF 5/5 | L1 5/5 | L2 5/5 | L3 5/5"));
    assert(touch_accepted_progress == (single ? "OFF 20/20 | ON 20/20" :
        "OFF 20/20 | L1 20/20 | L2 20/20 | L3 20/20"));
  }
  if (scenario == "missing_level")
    assert(touch_accepted_progress == "OFF 20/20 | L1 20/20 | L2 20/20 | L3 19/20");
  if (scenario == "missing_level_2_rejects")
    assert(touch_rejected_progress == "OFF 5/5 | L1 5/5 | L2 0/5 | L3 5/5");
  if (!baseline) assert(std::isnan(off.value) && std::isnan(on.value));
  clock_ms += 1800000;
  feed(100, 0, 2200);
  feed(1000, 0, 2200);
  if (baseline) {
    assert(off.publications == 0 && on.publications == 0);
  } else if (scenario == "enough" || scenario == "missing_level" || scenario == "missing_level_2_rejects") {
    assert(off.value == 75);
    if (scenario == "enough") assert(on.value == 76);
    else assert(std::isnan(on.value));
  } else {
    assert(std::isnan(off.value) && std::isnan(on.value));
  }
  assert(touch_power_action.calls == expected && !touch_long_action.calls);
  assert(bs_off_min_peak.state == 100 && bs_on_min_peak.state == 100);
}
'''

with TemporaryDirectory(prefix="touch-simple-advisory-") as directory:
    work = Path(directory)
    (work / "runner.cpp").write_text(runner)
    for lamp in (("master_bedroom_lamp",) if args.baseline else ("master_bedroom_lamp", "comp_room_lamp")):
        subprocess.run([sys.executable, native / "build_harness.py", lamp, "--simple-detector"], check=True)
        (work / "generated_engine.cpp").write_bytes((native / "generated_engine.cpp").read_bytes())
        binary = work / "detector"
        subprocess.run(["g++", "-std=c++17", "-O2", work / "runner.cpp", "-o", binary], check=True)
        if args.baseline:
            cases = ("baseline",)
        elif lamp == "comp_room_lamp":
            cases = ("enough",)
        else:
            cases = ("enough", "missing_level", "missing_level_2_rejects", "too_few", "too_short", "overlap")
        for case in cases:
            subprocess.run([binary, case, lamp], check=True)
            print("PASS", lamp, case, flush=True)
