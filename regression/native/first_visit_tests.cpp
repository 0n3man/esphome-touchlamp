#include "generated_engine.cpp"

void sample(unsigned duration, float value) {
  for (unsigned elapsed = 0; elapsed < duration; elapsed += 50) {
    clock_ms += 50;
    touch_sensor_obj.value = value * 500;
    tick();
  }
}

int main(int argc, char **argv) {
  if (argc == 6 && std::string(argv[1]) == "timing") {
    const unsigned duration = std::atoi(argv[2]);
    const float amplitude = std::atof(argv[3]);
    const int sign = std::atoi(argv[4]);
    const unsigned relay_age = std::atoi(argv[5]);
    sample(65000, 2200);
    high_level.state = power_switch.state = true;
    sample(relay_age, 2120);
    bs_on_min_peak.state = 90;
    sample(duration, 2120 + amplitude * sign);
    sample(4000, 2120);
    if (touch_power_action.calls + touch_long_action.calls > 1) return 1;
    std::printf("%u\t%.0f\t%d\t%u\t%s\n", duration, amplitude, sign, relay_age,
                touch_power_action.calls ? "short" : touch_long_action.calls ? "long" : "none");
    return 0;
  }
  if (argc != 3) return 2;
  const std::string scenario = argv[1];
  const int sign = std::atoi(argv[2]);
  constexpr float center = 2120;
  sample(65000, 2200);
  low_level.state = high_level.state = power_switch.state = true;
  sample(1800, center);
  if (scenario == "wide") {
    // Visit an unseen L2 with a wide window on a multi-level lamp.
    low_level.state = false;
    for (unsigned i = 0; i < 37; ++i) sample(50, center + (i % 2 ? 140 : -140));
  } else {
    sample(50, scenario == "spike" ? center + sign * 380 : center);
  }
  std::printf("%s sign=%d state=%d ref=%.1f\n", scenario.c_str(), sign,
              touch_state_code, touch_baseline);
  if (scenario == "matching")
    return touch_state_code == 0 && fabsf(touch_baseline - center) <= 1 ? 0 : 1;
  if (touch_state_code != 4 || touch_baseline != 0 ||
      touch_power_action.calls || touch_long_action.calls) return 1;
  // A full quiet window must have time to replace the noisy samples.
  sample(3000, center);
  return touch_state_code == 0 && fabsf(touch_baseline - center) <= 1 &&
      !touch_power_action.calls && !touch_long_action.calls ? 0 : 1;
}
