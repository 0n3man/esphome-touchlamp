"""Exercise quiet-time advice using the production Simple Engine lambda."""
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
  for (unsigned ms = 0; ms < duration; ms += 50) {
    clock_ms += 50;
    touch_sensor_obj.value = raw * 500;
    tick_simple();
  }
}

int main(int argc, char **argv) {
  const std::string scenario = argv[1];
  const bool single = std::string(argv[2]) == "comp_room_lamp";
  auto &off = touch_recommended_off_peak;
  auto &on = touch_recommended_on_peak;
  bs_off_min_peak.state = bs_on_min_peak.state = 100;
  feed(3000, 0);
#ifndef BASELINE
  const std::array<unsigned, 4> initial_minutes{240, 240, 240, 240};
  assert(touch_active_time_remaining == initial_minutes);
#endif
  for (unsigned relay = 0; relay <= (single ? 1U : 3U); ++relay) {
    feed(3000, relay);
    const unsigned accepted = scenario == "missing_touches" && relay != 0 ? 19 : 20;
    for (unsigned i = 0; i < accepted; ++i) {
      feed(550, relay, scenario == "overlap" ? 2310 : 2360);
      feed(1000, relay);
    }
    if (scenario == "mixed" && relay != 2) {
      for (unsigned i = 0; i < 5; ++i) {
        feed(550, relay, 2140);
        feed(1000, relay);
      }
#ifndef BASELINE
      assert(touch_active_time_remaining[relay] == 0);
#endif
      continue;
    }
    if (scenario == "overlap") {
      // Brief excursions fail the duration filter but still bound idle noise.
      feed(100, relay, 2275);
      feed(1000, relay);
    }
    if (scenario == "paused" && relay == 0) {
      touch_disabled.state = true;
      feed(14460000, relay);
      touch_disabled.state = false;
      feed(3000, relay);
#ifndef BASELINE
      assert(touch_active_time_remaining[0] == 240);
#endif
    }
    const bool incomplete = scenario == "incomplete" && relay == 2;
    if (incomplete) {
      clock_ms += 14400000;
      feed(1000, relay);
#ifndef BASELINE
      assert(touch_active_time_remaining[relay] == 240);
#endif
    }
    feed(incomplete ? 7200000 : 7205000, relay);
    if ((scenario == "quiet" && relay != 0) || incomplete) {
      feed(5000, 1);
      feed(3000, 2);
    }
    feed(incomplete ? 0 : 7205000, relay);
  }
  const char *reject_progress = single ? "OFF 0/5 | ON 0/5" :
      "OFF 0/5 | L1 0/5 | L2 0/5 | L3 0/5";
  if (scenario == "mixed") reject_progress = "OFF 5/5 | L1 5/5 | L2 0/5 | L3 5/5";
  assert(touch_rejected_progress == reject_progress);
  clock_ms += 1800000;
  feed(2000, 0);
  if (scenario == "overlap") {
    assert(std::isnan(off.value) && std::isnan(on.value));
  } else if (scenario == "mixed") {
    assert(off.value == 75 && on.value == 76);
  } else {
    assert(off.value == 40);
    if (scenario == "missing_touches" || scenario == "incomplete") assert(std::isnan(on.value));
    else assert(on.value == 40);
  }
#ifndef BASELINE
  if (scenario == "quiet")
    assert((touch_active_time_remaining == (single ? std::array<unsigned, 4>{0, 0, 240, 240} :
        std::array<unsigned, 4>{0, 0, 0, 0})));
  if (scenario == "incomplete") assert(touch_active_time_remaining[2] == 120);
  if (scenario == "quiet") {
    feed(100, 0, 2253);
    feed(1801000, 0);
    assert(off.value == 70);
  }
#endif
  assert(bs_off_min_peak.state == 100 && bs_on_min_peak.state == 100);
}
'''

baseline = "--baseline" in sys.argv
with TemporaryDirectory(prefix="touch-quiet-advisory-") as directory:
    work = Path(directory)
    (work / "runner.cpp").write_text(runner)
    for lamp in ("master_bedroom_lamp", "comp_room_lamp"):
        subprocess.run([sys.executable, native / "build_harness.py", lamp, "--simple-detector"], check=True)
        (work / "generated_engine.cpp").write_bytes((native / "generated_engine.cpp").read_bytes())
        binary = work / "detector"
        flags = ["-DBASELINE"] if baseline else []
        subprocess.run(["g++", "-std=c++17", "-O2", *flags, work / "runner.cpp", "-o", binary], check=True)
        cases = ("quiet",) if baseline or lamp == "comp_room_lamp" else (
            "quiet", "overlap", "incomplete", "missing_touches", "paused", "mixed"
        )
        for case in cases:
            subprocess.run([binary, case, lamp], check=True)
            print("PASS", lamp, case, flush=True)
