import yaml,re,pathlib,sys,os
root=pathlib.Path(__file__).resolve().parents[1]
engine_file=root/('candidate/packages/touch_engine_adaptive.yaml' if os.environ.get('TOUCH_CANDIDATE')=='1' else 'reference/packages/touch_engine_adaptive.yaml')
e=yaml.safe_load(engine_file.read_text())
lam=e['interval'][0]['then'][0]['lambda']
bs=yaml.safe_load((root/'reference/bs_lamp.yaml').read_text()) if False else None
lamp=sys.argv[1] if len(sys.argv)>1 else 'bs_lamp'
assert lamp in ('bs_lamp','ms_side_touch_lamp','master_bedroom_lamp','comp_room_lamp')
src=(root/f'reference/{lamp}.yaml').read_text()
sub=dict(re.findall(r'^  (\w+):\s*[\'\"]?([^\'\"\n]+)',src,re.M))
missing=set(re.findall(r'\$\{(\w+)\}',lam))-sub.keys()
assert not missing,missing
for k,v in sub.items():lam=lam.replace('${'+k+'}',v.strip())
header='''#include <cmath>\n#include <cstdint>\n#include <cstdio>\n#include <algorithm>\n#include <array>\n#include <cstring>\n#include <string>\nusing namespace std;\nstruct Switch {bool state=false;};\nstruct Sensor {float value=0; unsigned publications=0; float get_value(){return value;} void publish_state(float v){value=v; ++publications;}};\nstruct Script {int calls=0; void execute(){++calls;}};\nstatic unsigned ready_logs=0; static uint32_t clock_ms=0; uint32_t millis(){return clock_ms;}\n#define ESP_LOGI(tag,...) do{if(std::strcmp(tag,"touch_ready")==0) ++ready_logs;}while(0)\n#define ESP_LOGW(...) do{}while(0)\nSensor touch_sensor_obj; Sensor* touch_sensor=&touch_sensor_obj;\nSwitch touch_double_tap_required,bs_hand_contact,bs_touch_diagnostics,touch_disabled,low_level,high_level,power_switch;\nSwitch touch_experiment_enabled, touch_test_stepped_off, touch_waveform_capture; Switch touch_original_engine{true}; Switch touch_power_on_enabled{true};\nSwitch touch_test_session;
bool touch_test_start_requested=false,touch_test_next_requested=false,touch_test_miss_requested=false;
Sensor touch_recommended_off_peak,touch_recommended_on_peak;
Sensor touch_exp_raw,touch_exp_smooth,touch_exp_reference,touch_exp_median,touch_exp_min,touch_exp_max,touch_exp_spread,touch_exp_relay,touch_exp_age,touch_exp_samples;\nScript touch_power_action,touch_long_action;\nfloat touch_baseline=0,touch_idle_center=0,touch_filtered=0,touch_signal=0,touch_last_peak=0,touch_last_duration=0;\nfloat touch_offset_level_1=0,touch_offset_level_2=0,touch_offset_level_3=0;
std::array<unsigned, 4> touch_active_time_remaining{240, 240, 240, 240};\nfloat touch_persisted_off_anchor=99999;\nstd::string touch_learned_diagnostic,touch_pending_diagnostic,touch_rejected_progress,touch_accepted_progress; std::string touch_persistence_status; uint32_t touch_initial_snapshots=0,touch_routine_snapshots=0;\nstruct Number {float state;}; Number bs_off_min_peak{90},bs_on_min_peak{50};\nuint32_t bs_touch_max_interval_ms=0,bs_touch_late_75=0,bs_touch_late_100=0,bs_touch_interval_count=0;\nuint32_t touch_accepted_count=0,touch_rejected_count=0;\nint touch_lamp_state=0,touch_relay_number=0,touch_state_code=0;\nbool bs_manual_recovery_request=false,bs_dump_history_request=false;\n#define id(x) x\nvoid tick(){\n'''
if '--capture-reference-logs' in sys.argv[2:]:
    header = header.replace('#define ESP_LOGI(tag,...) do{if(std::strcmp(tag,"touch_ready")==0) ++ready_logs;}while(0)', """
#include <cstdarg>
#include <vector>
std::vector<std::string> reference_logs;
void capture_reference_log(const char *tag, const char *format, ...) {
  if (std::strcmp(tag, "touch_ready") == 0) ++ready_logs;
  if (std::strcmp(tag, "touch_ready") != 0 &&
      std::strcmp(tag, "touch_ready_detail") != 0 &&
      std::strcmp(tag, "touch_v58") != 0 &&
      std::strcmp(tag, "touch_v65_fix") != 0 &&
      std::strcmp(tag, "recovery40") != 0 &&
      std::strcmp(tag, "touch_wait") != 0 &&
      std::strcmp(tag, "touch_persist") != 0 &&
      std::strcmp(tag, "touch_simple") != 0 &&
      std::strcmp(tag, "touch_test") != 0) return;
  char message[512];
  va_list values;
  va_start(values, format);
  std::vsnprintf(message, sizeof(message), format, values);
  va_end(values);
  reference_logs.emplace_back(message);
}
#define ESP_LOGI(...) capture_reference_log(__VA_ARGS__)
""")
footer='\n}\n'
if '--simple-detector' in sys.argv[2:]:
    # Historical suites explicitly exercise the original engine. Experimental
    # tests use the real boot default, original-engine switch OFF.
    header = header.replace('Switch touch_original_engine{true};', 'Switch touch_original_engine;')
    detector = e['interval'][2]['then'][0]['lambda']
    for k, v in sub.items():
        detector = detector.replace('${' + k + '}', v.strip())
    assert '${' not in detector
    footer += '\nvoid tick_simple() {\n' + detector + '\n}\n'

(root/'native/generated_engine.cpp').write_text(header+lam+footer)
(root/'native/active_lamp.txt').write_text(lamp+'\n')
print('Extracted real lambda:',len(lam),'chars')
