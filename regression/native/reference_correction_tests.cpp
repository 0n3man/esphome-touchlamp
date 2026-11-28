#include "generated_engine.cpp"

void sample(unsigned duration, float value) {
  for (unsigned elapsed = 0; elapsed < duration; elapsed += 50) {
    clock_ms += 50;
    touch_sensor_obj.value = value * TOUCH_RAW_SCALE;
    tick();
  }
}

void relay(unsigned level) {
  power_switch.state = level != 0;
  low_level.state = (level & 1) != 0;
  high_level.state = (level & 2) != 0;
}

unsigned events(const char *name) {
  return std::count_if(reference_logs.begin(), reference_logs.end(), [name](const auto &line) {
    return line.find(name) != std::string::npos;
  });
}

void require(bool condition, const char *message) {
  if (!condition) {
    std::fprintf(stderr, "%s at %u ms, state=%d baseline=%.2f filtered=%.2f\n",
                 message, clock_ms, touch_state_code, touch_baseline, touch_filtered);
    std::exit(1);
  }
}

int main(int argc, char **argv) {
  const std::string scenario = argv[1];
  const unsigned level = std::atoi(argv[2]);
  const float prior = std::atof(argv[3]);
  const float observed = std::atof(argv[4]);
  const float settled = std::atof(argv[5]);
  const bool paired = scenario == "paired" || scenario == "trusted_baseline" ||
      scenario == "trusted_transient" || scenario == "persist";
  if (paired) sample(650000, 2200);
  relay(level);
  sample(20000, prior);
  require(std::fabs(touch_baseline - prior) < 1 && touch_state_code == 0, "initial ON reference");
  if (scenario == "wait_release") {
    reference_logs.clear();
    sample(4500, prior + 200);
    require(touch_state_code == 6, "hold did not enter wait-release");
    bs_hand_contact.state = true;
    sample(16000, prior + 200);
    require(events("WAIT_RELEASE_EXTENDED") == 1 && events("AUTO SUCCESS") == 0,
            "wait-release event repeated or marked contact was learned");
    require(events("reason=hand_marker") == 1, "wait-release reason missing");
    bs_hand_contact.state = false;
    sample(3000, prior);
    require(touch_state_code == 0 && std::fabs(touch_baseline - prior) < 1,
            "held touch changed the reference");
    require(touch_power_action.calls == 0 && touch_long_action.calls == 0, "held touch acted");
    for (const auto &message : reference_logs) std::puts(message.c_str());
    return 0;
  }
  if (scenario == "persist") {
    relay(0);
    sample(650000, 2200);
    require(touch_initial_snapshots == 2, "initial OFF and ON snapshots");
  }
  relay(level == 1 ? 0 : 1);
  sample(level == 1 ? 10000 : 2200, paired ? 2200 : 2100);
  reference_logs.clear();
  relay(level);
  if (scenario == "trusted_baseline" || scenario == "trusted_transient") {
    sample(1200, observed);
    sample(50, prior - 80);
  } else {
    sample(1250, observed);
  }

  if (scenario == "baseline") {
    sample(1550, observed);
    require(events("CALIBRATE_DEFER") == 1 && events("SAME_READY") == 1,
            "expected established-reference defer and early readiness");
    sample(24000, settled);
    require(events("AUTO SUCCESS") == 1 && std::fabs(touch_baseline - settled) < 1,
            "expected overlong recovery at displaced center");
  } else if (scenario == "trusted_baseline") {
    require(touch_state_code == 0 && std::fabs(touch_baseline - prior) < 1,
            "expected trusted prediction to accept filtered plateau");
    sample(100, observed);
    require(events("method=trusted_prediction") >= 1, "expected trusted readiness");
    sample(24000, settled);
    require(events("AUTO SUCCESS") == 1, "expected overlong recovery after trusted readiness");
  } else if (scenario == "transient" || scenario == "trusted_transient") {
    require(touch_state_code == 4 && events("SAME_READY") == 0, "transient armed engine");
    sample(450, settled);
    sample(5500, prior);
    require(touch_state_code == 0 && std::fabs(touch_baseline - prior) < 1,
            "transient was learned");
  } else {
    require(touch_state_code == 4 && events("SAME_READY") == 0,
            "premature readiness against displaced reference");
    if (scenario == "marked") bs_hand_contact.state = true;
    if (scenario == "unstable") {
      for (unsigned i = 0; i < 20; ++i) sample(600, i % 2 ? observed - 120 : observed + 120);
    } else {
      sample(scenario == "marked" ? 9000 : 5500, settled);
    }
    if (scenario == "marked" || scenario == "unstable") {
      require(touch_state_code == 4 && std::fabs(touch_baseline - prior) < 2,
              "marked or unstable signal was learned");
      require(events("SAME_READY") == 0, "marked or unstable signal armed engine");
      bs_hand_contact.state = false;
    }
    sample(11000, settled);
    require(touch_state_code == 0 && std::fabs(touch_baseline - settled) < 2,
            "verified center did not replace displaced reference");
    require(events("SAME_READY") == 1 && events("AUTO SUCCESS") == 0,
            "expected one readiness event without overlong recovery");
    const unsigned extended = events("CALIBRATION_EXTENDED");
    require(extended == (scenario == "marked" || scenario == "unstable"),
            "expected a diagnostic only for extended calibration");
    if (scenario == "marked") require(events("reason=hand_marker") == 1,
                                       "marked calibration reason missing");
    if (paired) {
      char offset[48];
      std::snprintf(offset, sizeof(offset), "L%u %.1f", level, settled - 2200);
      require(touch_learned_diagnostic.find(offset) != std::string::npos, "paired offset missing");
    }
    relay(level == 1 || scenario == "persist" ? 0 : 1);
    sample(scenario == "persist" ? 650000 : 10000, paired ? 2200 : 2100);
    if (scenario == "persist") require(touch_initial_snapshots == 2 && touch_routine_snapshots == 0 &&
                                        std::fabs(touch_offset_level_2 - (prior - 2200)) < 1,
                                        "correction bypassed the routine persistence gate");
    relay(level);
    sample(1600, settled);
    require(touch_state_code == 0 && std::fabs(touch_baseline - settled) < 2,
            "corrected revisit lost fast readiness");
  }
  require(touch_power_action.calls == 0 && touch_long_action.calls == 0, "false relay action");
  for (const auto &message : reference_logs) std::puts(message.c_str());
}
