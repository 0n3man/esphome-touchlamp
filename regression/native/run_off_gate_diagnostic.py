"""Check the actual OFF gate log emitted by the simple detector."""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

native = Path(__file__).resolve().parent
subprocess.run([sys.executable, native / "build_harness.py", "master_bedroom_lamp",
                "--simple-detector", "--capture-reference-logs"], check=True)
generated = (native / "generated_engine.cpp").read_text()
needle = 'std::strcmp(tag, "touch_wait") != 0) return;'
assert needle in generated
generated = generated.replace(
    needle, 'std::strcmp(tag, "touch_wait") != 0 && std::strcmp(tag, "touch_simple") != 0) return;'
)
source = r'''
#include "generated_engine.cpp"
#include <cassert>

void feed(unsigned duration, float raw) {
  for (unsigned elapsed = 0; elapsed < duration; elapsed += 50) {
    clock_ms += 50;
    touch_sensor_obj.value = raw * 500;
    tick();
    tick_simple();
  }
}

bool logged(const char *fragment) {
  return std::any_of(reference_logs.begin(), reference_logs.end(), [fragment](const auto &line) {
    return line.find(fragment) != std::string::npos;
  });
}

int main(int argc, char **argv) {
  const bool capture = std::string(argv[1]) == "capture";
  bs_off_min_peak.state = 120;
  touch_test_stepped_off.state = true;
  feed(15000, 2060);
  touch_waveform_capture.state = capture;
  feed(500, 2060);
  feed(250, 2125);
  feed(500, 2170);
  feed(800, 2060);
  assert(touch_power_action.calls == 0 && touch_long_action.calls == 0);
  assert(logged("slider=120.0 stepped=1 double=0") == capture);
  assert(logged("path=direct slider=120.0 gate=120.0 delta=65.0 step=65.0 sharp=1 outcome=pending") == capture);
  assert(logged("path=step slider=120.0 gate=120.0 delta=110.0 step=45.0 sharp=1 outcome=blocked") == capture);
  feed(650, 2220);
  feed(800, 2060);
  assert(touch_power_action.calls == 1 && touch_long_action.calls == 0);
  assert(logged("action=short minimum=120.0"));
  assert(logged("path=direct slider=120.0 gate=120.0 delta=160.0 step=160.0 sharp=1 outcome=accepted") == capture);
  if (capture) {
    touch_waveform_capture.state = false;
    reference_logs.clear();
    feed(500, 2060);
    feed(500, 2125);
    assert(!logged("OFF_GATE"));
  }
  std::printf("PASS %s: blocked 110, accepted 160, minimum 120\n", argv[1]);
}
'''
with TemporaryDirectory(prefix="off-gate-diag-") as directory:
    work = Path(directory)
    (work / "generated_engine.cpp").write_text(generated)
    (work / "test.cpp").write_text(source)
    binary = work / "test"
    subprocess.run(["g++", "-std=c++17", "-O2", work / "test.cpp", "-o", binary], check=True)
    for scenario in ("capture", "no-capture"):
        subprocess.run([binary, scenario], check=True)
