"""Exercise the real waveform interval extracted from the reference package."""
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

import yaml

root = Path(__file__).resolve().parents[1]
package = yaml.safe_load((root / "reference/packages/touch_engine_adaptive.yaml").read_text())
observer = package["interval"][1]["then"][0]["lambda"]
switch = next(item for item in package["switch"] if item["id"] == "touch_waveform_capture")
assert switch["restore_mode"] == "ALWAYS_OFF"
assert package["interval"][1]["interval"] == "50ms"
lamp = (root / "reference/bs_lamp.yaml").read_text()
for name in ("touch_raw_scale", "touch_state_expression"):
    value = re.search(rf"^  {name}: '([^']+)'$", lamp, re.MULTILINE).group(1)
    observer = observer.replace("${" + name + "}", value)

source = r'''
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <string>
#include <vector>

struct Switch {
  bool state = false;
  void turn_off() { state = false; }
};
Switch touch_waveform_capture, bs_hand_contact, low_level, high_level;
struct Sensor {
  float value = 1060000;
  float get_value() const { return value; }
} sensor;
Sensor *touch_sensor = &sensor;
float touch_baseline = 2110;
int touch_state_code = 4;
uint32_t now_ms = 0;
uint32_t millis() { return now_ms; }
std::vector<std::string> messages;
template<class... Args> void log(const char *format, Args... args) {
  char buf[256];
  std::snprintf(buf, sizeof(buf), format, args...);
  messages.emplace_back(buf);
}
#define id(variable) variable
#define ESP_LOGI(tag, ...) log(__VA_ARGS__)
void tick() {
''' + observer + r'''
}
int main() {
  tick();
  assert(messages.empty());
  std::puts("PASS disabled observer is quiet");

  now_ms = 1000;
  touch_waveform_capture.state = true;
  tick();
  assert(messages.at(0) == "BEGIN capture=1000 period_ms=50 limit_ms=20000");
  assert(messages.at(1) == "S capture=1000 n=0 t=1000 relay=0 hand=0 raw=2120.00 ref=2110.00 state=4");

  now_ms = 1125;
  bs_hand_contact.state = true;
  low_level.state = high_level.state = true;
  touch_state_code = 2;
  sensor.value = 1100000;
  tick();
  assert(messages.back() == "S capture=1000 n=1 t=1125 relay=3 hand=1 raw=2200.00 ref=2110.00 state=2");
  std::puts("PASS sampled relay, marker and raw changes with actual timestamps");

  now_ms = 1150;
  touch_waveform_capture.state = false;
  tick();
  assert(messages.back() == "END capture=1000 t=1150 samples=2 reason=manual");
  std::puts("PASS manual stop records sample count");

  now_ms = 1200;
  touch_waveform_capture.state = true;
  tick();
  assert(messages.back().find("capture=1200 n=0") != std::string::npos);
  now_ms = 21199;
  tick();
  assert(messages.back().find("capture=1200 n=1") != std::string::npos);
  now_ms = 21200;
  tick();
  assert(!touch_waveform_capture.state);
  assert(messages.back() == "END capture=1200 t=21200 samples=2 reason=timeout");
  tick();
  assert(messages.size() == 8);
  std::puts("PASS timeout stops logging and resets for the next capture");

  now_ms = UINT32_MAX - 1000;
  touch_waveform_capture.state = true;
  tick();
  now_ms += 20000;
  tick();
  assert(!touch_waveform_capture.state && messages.back().find("reason=timeout") != std::string::npos);
  std::puts("PASS uptime wrap");
}
'''
with TemporaryDirectory(prefix="touch-waveform-") as temp:
    path = Path(temp)
    (path / "observer.cpp").write_text(source)
    subprocess.run(["g++", "-std=c++17", "-O2", "-Wall", "-Wextra",
                    path / "observer.cpp", "-o", path / "observer"], check=True)
    subprocess.run([path / "observer"], check=True)
