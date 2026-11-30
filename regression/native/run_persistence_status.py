"""Exercise the quiet-signal status and unchanged write eligibility."""
import argparse
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

native = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("--baseline", action="store_true")
args = parser.parse_args()
source = r'''
#include "generated_engine.cpp"
#include <cassert>

void feed(unsigned duration, float raw) {
  for (unsigned elapsed = 0; elapsed < duration; elapsed += 50) {
    clock_ms += 50;
    touch_sensor_obj.value = raw * 500;
    tick();
  }
}

int main(int argc, char **argv) {
  assert(argc == 3);
  const bool pending = std::string(argv[1]) == "pending";
  const bool baseline = std::string(argv[2]) == "baseline";
  if (!pending) touch_persisted_off_anchor = 500;
  feed(595000, 500);
  bs_hand_contact.state = true;
  feed(30000, 500);
  feed(250, 535);
  bs_hand_contact.state = false;
  reference_logs.clear();
  feed(50, 535);
  assert(touch_initial_snapshots == 0 && touch_routine_snapshots == 0);
  std::printf("%s: %s\n", argv[1], touch_persistence_status.c_str());
  if (baseline) {
    assert(touch_persistence_status == "Waiting for quiet OFF signal");
    return 0;
  }
  assert(touch_persistence_status == (pending
      ? "Calibration update pending - waiting for quiet OFF signal"
      : "No meaningful calibration change"));
  if (!pending) {
    for (const auto &message : reference_logs) assert(message.rfind("STATUS ", 0) != 0);
  }
  feed(3000, 500);
  assert(touch_initial_snapshots == (pending ? 1U : 0U));
  assert(touch_routine_snapshots == 0 && std::fabs(touch_persisted_off_anchor - 500) < 1);
}
'''
subprocess.run([sys.executable, native / "build_harness.py", "bs_lamp",
                "--capture-reference-logs"], check=True)
generated = (native / "generated_engine.cpp").read_text()
needle = 'std::strcmp(tag, "touch_wait") != 0) return;'
assert needle in generated
generated = generated.replace(
    needle, 'std::strcmp(tag, "touch_wait") != 0 && std::strcmp(tag, "touch_persist") != 0) return;'
)
with TemporaryDirectory(prefix="touch-persist-status-") as directory:
    work = Path(directory)
    binary = work / "test"
    (work / "generated_engine.cpp").write_text(generated)
    (work / "test.cpp").write_text(source)
    subprocess.run(["g++", "-std=c++17", "-O2", work / "test.cpp", "-o", binary], check=True)
    for scenario in ("unchanged", "pending"):
        subprocess.run([binary, scenario, "baseline" if args.baseline else "candidate"], check=True)
        print("PASS", scenario, flush=True)
