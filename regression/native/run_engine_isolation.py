"""Exercise runtime selection and shared diagnostics with both shipping lambdas."""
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
  for (unsigned elapsed = 0; elapsed < duration; elapsed += 50) {
    clock_ms += 50;
    touch_sensor_obj.value = raw * 500;
    tick();
    tick_simple();
  }
}

bool logged(const char *prefix) {
  for (const std::string &entry : reference_logs)
    if (entry.find(prefix) == 0) return true;
  return false;
}

int main(int argc, char **argv) {
  const bool baseline = std::string(argv[1]) == "baseline";
  bs_hand_contact.state = true;
  touch_experiment_enabled.state = true;
  feed(20000, 0, 2200);
  assert(logged("CALIBRATION_EXTENDED") == baseline);
  assert(bs_touch_interval_count > 350 && touch_exp_raw.publications > 10);
  if (baseline) return 0;
  assert(touch_persistence_status == "Paused while Simple Engine is active");
  assert(touch_state_code == 0 && std::fabs(touch_baseline - 2200) < 1);
  assert(!touch_initial_snapshots && !touch_routine_snapshots);

  bs_hand_contact.state = false;
  feed(650, 0, 2400);
  feed(650, 0, 2200);
  assert(touch_power_action.calls == 1 && !touch_long_action.calls);
  assert(touch_last_peak >= 190 && touch_last_duration >= 600);
  printf("PASS isolated Simple gesture and shared diagnostics\n");

  // Return to the Original Engine on a level it has never observed.
  touch_original_engine.state = true;
  feed(50, 2, 2000);
  assert(touch_state_code == 4 && touch_relay_number == 2);
  feed(11000, 2, 2000);
  assert(touch_state_code == 0 && std::fabs(touch_baseline - 2000) < 10);
  assert(touch_power_action.calls == 1);
  feed(650, 2, 2270);
  feed(1800, 2, 2000);
  assert(touch_power_action.calls == 2 && !touch_long_action.calls);
  printf("PASS original revalidates relay before handling a gesture\n");

  touch_original_engine.state = false;
  feed(50, 2, 2010);
  assert(touch_state_code == 8);
  feed(2000, 2, 2010);
  assert(touch_state_code == 0 && std::fabs(touch_baseline - 2010) < 1);
  assert(touch_power_action.calls == 2);
  printf("PASS Simple rearms on switch back without a phantom gesture\n");
}
'''

subprocess.run([sys.executable, native / "build_harness.py", "master_bedroom_lamp",
                "--simple-detector", "--capture-reference-logs"], check=True)
with TemporaryDirectory(prefix="touch-engine-isolation-") as directory:
    work = Path(directory)
    (work / "generated_engine.cpp").write_bytes((native / "generated_engine.cpp").read_bytes())
    (work / "runner.cpp").write_text(runner)
    binary = work / "detector"
    subprocess.run(["g++", "-std=c++17", "-O2", work / "runner.cpp", "-o", binary], check=True)
    subprocess.run([binary, "baseline" if args.baseline else "candidate"], check=True)
    if args.baseline:
        print("PASS reproduced adaptive CALIBRATION_EXTENDED in Simple mode")
