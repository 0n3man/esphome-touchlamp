"""Native reproduction and verification of the opt-in OFF follow-through."""
import argparse
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

parser = argparse.ArgumentParser()
modes = parser.add_mutually_exclusive_group()
modes.add_argument("--baseline", action="store_true")
modes.add_argument("--previous-timing", action="store_true")
args = parser.parse_args()
native = Path(__file__).resolve().parent

runner = r'''
#include "generated_engine.cpp"
#include <cassert>

void steady(unsigned duration, float raw) {
  for (unsigned elapsed = 0; elapsed < duration; elapsed += 50) {
    clock_ms += 50;
    touch_sensor_obj.value = raw * 500;
    tick_simple();
  }
}

int main(int argc, char **argv) {
  const std::string scenario = argv[1];
  const std::string mode = argv[2];
  const bool baseline = mode == "baseline";
  const bool first_edge = mode == "candidate";
  const float sign = scenario == "negative" ? -1.0f : 1.0f;
  bs_off_min_peak.state = 80;
  touch_test_stepped_off.state = scenario != "disabled";
  steady(2000, 2070);
  const bool sharp_case = scenario == "sharp" || scenario == "boundary" || scenario == "too_short";
  steady(scenario == "expired" ? 400 : scenario == "too_short" ? 100 : 300,
         2070 + sign * 76);
  float second = 101;
  if (sharp_case) second = 122;
  if (scenario == "below_gate") second = 79;
  if (scenario == "reversal") second = 72;
  if (scenario == "inhibit") touch_power_on_enabled.state = false;
  steady(scenario == "boundary" ? 800 : scenario == "too_short" ? 150 : 250,
         2070 + sign * second);
  steady(650, 2070);
  const bool should_short = (scenario == "sharp" && first_edge) ||
      (scenario == "boundary" && !first_edge) ||
      (!baseline && (scenario == "positive" || scenario == "negative"));
  assert(touch_power_action.calls == static_cast<unsigned>(should_short));
  assert(touch_long_action.calls == static_cast<unsigned>(scenario == "boundary" && first_edge));
}
'''

subprocess.run([sys.executable, native / "build_harness.py", "master_bedroom_lamp",
                "--simple-detector"], check=True)
with TemporaryDirectory(prefix="touch-follow-through-") as work:
    build = Path(work)
    (build / "generated_engine.cpp").write_bytes((native / "generated_engine.cpp").read_bytes())
    (build / "runner.cpp").write_text(runner)
    binary = build / "detector"
    subprocess.run(["g++", "-std=c++17", "-O2", build / "runner.cpp", "-o", binary], check=True)
    scenarios = ("positive", "negative", "sharp", "below_gate", "reversal", "expired",
                 "disabled", "inhibit", "boundary", "too_short")
    mode = "baseline" if args.baseline else "previous-timing" if args.previous_timing else "candidate"
    for scenario in scenarios:
        subprocess.run([binary, scenario, mode], check=True)
        print("PASS", scenario, flush=True)
    print(f"{len(scenarios)} checks passed")
