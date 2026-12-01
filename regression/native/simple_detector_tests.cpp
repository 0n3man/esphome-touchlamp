#include "generated_engine.cpp"
#include <cassert>

void sample(unsigned elapsed, float raw, unsigned relay) {
  clock_ms += elapsed;
  low_level.state = (relay & 1) != 0;
  high_level.state = (relay & 2) != 0;
  power_switch.state = relay != 0;
  touch_sensor_obj.value = raw * 500;
  tick();
  tick_simple();
}

void feed(unsigned duration, float raw, unsigned relay) {
  for (unsigned elapsed = 0; elapsed < duration; elapsed += 50) sample(50, raw, relay);
}

int main(int argc, char **argv) {
  assert(!touch_original_engine.state);
  bs_on_min_peak.state = 80;
  bs_off_min_peak.state = 120;
  const std::string scenario = argv[1];
  if (scenario == "replay") {
    unsigned elapsed, relay;
    float raw;
    while (scanf("%u %u %f", &elapsed, &relay, &raw) == 3) {
      int previous_power = touch_power_action.calls;
      int previous_long = touch_long_action.calls;
      sample(elapsed, raw, relay);
      if (touch_power_action.calls != previous_power) printf("%u short\n", clock_ms);
      if (touch_long_action.calls != previous_long) printf("%u long\n", clock_ms);
    }
    return 0;
  }
  const unsigned level = argc > 2 ? atoi(argv[2]) : 1;
  const int sign = scenario == "negative" ? -1 : 1;
  feed(15000, 2200, level);
  if (scenario == "drift") {
    for (unsigned i = 0; i < 250; ++i) sample(50, 2200 + i * .8f, level);
    assert(touch_power_action.calls == 0 && touch_long_action.calls == 0);
    feed(600, 2640, level);
    feed(650, 2400, level);
    assert(touch_power_action.calls == 1 && touch_long_action.calls == 0);
  } else if (scenario == "relay") {
    feed(2000, 2700, 0);
    feed(2000, 2050, level);
    assert(!touch_power_action.calls && !touch_long_action.calls);
    feed(650, 2300, level);
    feed(600, 2050, level);
    assert(touch_power_action.calls == 1 && !touch_long_action.calls);
  } else if (scenario == "restart") {
    feed(600, 2450, level);
    feed(1000, 2200, 0);
    assert(!touch_power_action.calls && !touch_long_action.calls);
  } else if (scenario == "disable" || scenario == "away") {
    touch_disabled.state = scenario == "disable";
    touch_power_on_enabled.state = scenario != "away";
    feed(1300, 2200, 0);
    feed(650, 2450, 0);
    feed(650, 2200, 0);
    assert(!touch_power_action.calls && !touch_long_action.calls);
  } else if (scenario == "double") {
    touch_double_tap_required.state = true;
    feed(600, 2450, level);
    feed(800, 2200, level);
    assert(!touch_power_action.calls && !touch_long_action.calls);
    feed(600, 2450, level);
    feed(650, 2200, level);
    assert(touch_power_action.calls == 1 && !touch_long_action.calls);
  } else if (scenario == "long" || scenario == "overlong") {
    feed(scenario == "long" ? 1600 : 4800, 2450, level);
    feed(650, 2200, level);
    assert(!touch_power_action.calls && touch_long_action.calls == (scenario == "long"));
  } else if (scenario == "rebound") {
    feed(550, 2500, level);
    feed(100, 2210, level);
    feed(750, 2500, level);
    feed(650, 2200, level);
    assert(!touch_power_action.calls && touch_long_action.calls == 1);
  } else if (scenario == "toggle") {
    feed(650, 2470, level);
    touch_original_engine.state = true;
    feed(1600, 2200, level);
    assert(!touch_power_action.calls && !touch_long_action.calls);
    // Selection starts live calibration because Simple mode paused it.
    for (unsigned elapsed = 0; touch_state_code != 0 && elapsed < 15000; elapsed += 50)
      sample(50, 2200, level);
    assert(touch_state_code == 0);
    assert(!touch_power_action.calls && !touch_long_action.calls);
    feed(650, 2470, level);
    feed(1500, 2200, level);
    assert(touch_power_action.calls == 1 && !touch_long_action.calls);
    touch_original_engine.state = false;
    feed(1200, 2200, level);
    feed(650, 2470, level);
    feed(650, 2200, level);
    assert(touch_power_action.calls == 2 && !touch_long_action.calls);
  } else {
    feed(650, 2200 + sign * 250, level);
    feed(650, 2200, level);
    assert(touch_power_action.calls == 1 && !touch_long_action.calls);
  }
}
