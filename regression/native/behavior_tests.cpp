#include <iostream>
#include <cstdlib>
#include <string>
#include "generated_engine.cpp"
#ifndef TOUCH_RAW_SCALE
#define TOUCH_RAW_SCALE 1
#endif
void run(int ms,float raw){for(int i=0;i<ms;i+=50){clock_ms+=50;touch_sensor_obj.value=raw*TOUCH_RAW_SCALE;tick();}}
void touch(int duration,int after=650,float amplitude=180,float baseline=500){run(duration,baseline+amplitude);run(after,baseline);}
int main(int argc,char**argv){std::string scenario=argc>1?argv[1]:"";
if(scenario=="predicted_offset") touch_offset_level_1=130;
run(65000,500);
// Phase 7: early-readiness safety boundaries.
if(scenario=="first_level_1s") {low_level.state=true;power_switch.state=true;run(1000,630);touch(650,1500,180,630);return touch_power_action.calls==0?0:1;}
if(scenario=="first_level_2s") {low_level.state=true;power_switch.state=true;run(2000,630);touch(650,1500,180,630);return touch_power_action.calls==1?0:1;}
if(scenario=="first_level_marked") {low_level.state=true;power_switch.state=true;bs_hand_contact.state=true;run(2500,630);touch(650,1500,180,630);return touch_power_action.calls==0?0:1;}
if(scenario=="first_level_spike") {low_level.state=true;power_switch.state=true;run(2000,630);run(50,810);run(2000,630);return touch_power_action.calls==0&&touch_long_action.calls==0?0:1;}
// Phase 6: calibration lifecycle and hostile relay-transition traces.
if(scenario=="first_level_5s") {low_level.state=true;power_switch.state=true;run(5000,630);touch(650,1500,180,630);return touch_power_action.calls==1?0:1;}
if(scenario=="first_level_10s") {low_level.state=true;power_switch.state=true;run(10000,630);touch(650,1500,180,630);return touch_power_action.calls==1?0:1;}
if(scenario=="first_level_20s") {low_level.state=true;power_switch.state=true;run(20000,630);touch(650,1500,180,630);return touch_power_action.calls==1?0:1;}
if(scenario=="first_level_30s") {low_level.state=true;power_switch.state=true;run(30000,630);touch(650,1500,180,630);return touch_power_action.calls==1?0:1;}
if(scenario=="predicted_offset_wrong") {touch_offset_level_1=-130;low_level.state=true;power_switch.state=true;run(2500,630);touch(650,1500,180,630);std::cout<<"actions="<<touch_power_action.calls<<" baseline="<<touch_baseline<<"\n";return touch_power_action.calls<=1?0:1;}
if(scenario=="predicted_offset_revisit") {touch_offset_level_1=130;low_level.state=true;power_switch.state=true;run(2500,630);touch(650,1500,180,630);run(5000,630);low_level.state=false;power_switch.state=false;run(15000,500);low_level.state=true;power_switch.state=true;run(2500,630);touch(650,1500,180,630);std::cout<<"actions="<<touch_power_action.calls<<"\n";return touch_power_action.calls==2?0:1;}
if(scenario=="relay_burst_no_touch") {low_level.state=true;power_switch.state=true;for(int i=0;i<30;i++){run(100,630+(i%2?120:-120));}run(20000,630);return touch_power_action.calls==0&&touch_long_action.calls==0?0:1;}
if(scenario=="relay_jitter_no_touch") {low_level.state=true;power_switch.state=true;for(int i=0;i<500;i++){run(50,630+((i*17)%25)-12);}return touch_power_action.calls==0&&touch_long_action.calls==0?0:1;}
if(scenario=="off_on_off_idle") {low_level.state=true;power_switch.state=true;run(18000,630);low_level.state=false;power_switch.state=false;run(18000,500);return touch_power_action.calls==0&&touch_long_action.calls==0?0:1;}
if(scenario=="recovery_during_relay") {low_level.state=true;power_switch.state=true;run(2000,630);bs_manual_recovery_request=true;run(20000,630);return touch_power_action.calls==0&&touch_long_action.calls==0?0:1;}
if(scenario=="post_relay_45s_touch") {low_level.state=true;power_switch.state=true;run(45000,630);touch(650,1500,180,630);return touch_power_action.calls==1?0:1;}
if(scenario=="idle_jitter") {for(int i=0;i<1200;i++){float v=500+((i*37)%23)-11;run(50,v);}return touch_power_action.calls==0&&touch_long_action.calls==0?0:1;}
if(scenario=="isolated_spikes") {for(int i=0;i<80;i++){run(750,500);run(50,500+(i%2?180:-180));run(300,500);}return touch_power_action.calls==0&&touch_long_action.calls==0?0:1;}
if(scenario=="slow_drift") {for(int i=0;i<1200;i++){run(50,500+i*0.025f);}return touch_power_action.calls==0&&touch_long_action.calls==0?0:1;}
if(scenario=="idle_after_relay") {low_level.state=true;power_switch.state=true;run(65000,630);return touch_power_action.calls==0&&touch_long_action.calls==0?0:1;}
if(scenario=="double_two_separate") {touch_double_tap_required.state=true;touch(650,3000);touch(650,3000);return touch_power_action.calls==0?0:1;}
if(scenario=="double_three_taps") {touch_double_tap_required.state=true;touch(650,500);touch(650,1600);touch(650,1600);return touch_power_action.calls==1?0:1;}
if(scenario=="off_block_early") {touch_double_tap_required.state=true;touch(1400,1500);return touch_power_action.calls==0&&touch_long_action.calls==0?0:1;}
if(scenario=="on_short") {low_level.state=true;power_switch.state=true;run(65000,500);touch(650,1500);return touch_power_action.calls==1?0:1;}
if(scenario=="repeat_short") {touch(650,2500);touch(650,2500);return touch_power_action.calls==2?0:1;}
if(scenario=="post_recovery_short") {bs_manual_recovery_request=true;run(45000,500);touch(650,1500);return touch_power_action.calls==1?0:1;}
// Phase 5: polarity timing sweep and timing boundary checks.
for(int gap : {2500,3000,3500,5000,8000,12000}) {
  for(int polarity : {1,-1}) {
    std::string label=std::string(polarity==1?"pos_to_neg_":"neg_to_pos_")+std::to_string(gap);
    if(scenario==label) {
      touch(650,gap,180*polarity);
      touch(650,2500,-180*polarity);
      std::cout<<"actions="<<touch_power_action.calls<<" accepted="<<touch_accepted_count<<" rejected="<<touch_rejected_count<<" peak="<<touch_last_peak<<"\n";
      return touch_power_action.calls==(gap>=3500?2:1)?0:1;
    }
  }
}
for(int gap : {1500,2000,2150,2200,2250,2400,2600}) {
  if(scenario=="double_gap_"+std::to_string(gap)) {
    touch_double_tap_required.state=true;
    touch(650,gap);
    touch(650,1600);
    std::cout<<"actions="<<touch_power_action.calls<<" accepted="<<touch_accepted_count<<"\n";
    // gap is post-touch raw idle time, not necessarily release-to-onset interval.
    // Verify the observed release-gap behavior for these synthetic traces.
    return touch_power_action.calls==(gap<=2200?1:0)?0:1;
  }
}
if(scenario=="negative_after_positive") {touch(650,2500,180);touch(650,2500,-180);return touch_power_action.calls==1?0:1;}
if(scenario=="positive_after_negative") {touch(650,2500,-180);touch(650,2500,180);return touch_power_action.calls==1?0:1;}
if(scenario=="overlong_shift_down") {run(3500,680);run(35000,140);std::cout<<"state="<<touch_state_code<<" actions="<<touch_power_action.calls<<"\n";return touch_state_code==0 && touch_power_action.calls==0 && touch_long_action.calls==0?0:1;}
if(scenario=="overlong_shift_up") {run(3500,320);run(35000,860);std::cout<<"state="<<touch_state_code<<" actions="<<touch_power_action.calls<<"\n";return touch_state_code==0 && touch_power_action.calls==0 && touch_long_action.calls==0?0:1;}
if(scenario=="off_weak_long") {touch(1600,1500,70);std::cout<<"actions="<<touch_long_action.calls<<"\n";return touch_long_action.calls==0 && touch_power_action.calls==0?0:1;}
if(scenario=="off_strong_long") {touch(1600,1500,180);std::cout<<"actions="<<touch_long_action.calls<<"\n";return touch_long_action.calls==1?0:1;}
if(scenario=="overlong_no_action") {touch(3500,1500,180);return touch_long_action.calls==0&&touch_power_action.calls==0?0:1;}
if(scenario=="idle") {run(10000,500);return touch_power_action.calls==0&&touch_long_action.calls==0?0:1;}
if(scenario=="positive") {touch(650,1500,180);return touch_power_action.calls==1?0:1;}
if(scenario=="negative") {touch(650,1500,-180);return touch_power_action.calls==1?0:1;}
if(scenario=="weak") {touch(650,1500,10);return touch_power_action.calls==0?0:1;}
if(scenario=="double_single") {touch_double_tap_required.state=true;touch(650,1500);return touch_power_action.calls==0?0:1;}
if(scenario=="double_timeout") {touch_double_tap_required.state=true;touch(650,2500);touch(650,1800);return touch_power_action.calls==0?0:1;}
if(scenario=="double_pair") {touch_double_tap_required.state=true;touch(650,500);touch(650,1500);return touch_power_action.calls==1?0:1;}
if(scenario=="long_off_block") {touch_double_tap_required.state=true;touch(2000,1500);return touch_power_action.calls==0&&touch_long_action.calls==0?0:1;}
if(scenario=="long_off_normal") {touch(2000,1500);return touch_long_action.calls==1?0:1;}
if(scenario=="long_on_double") {touch_double_tap_required.state=true;low_level.state=true;power_switch.state=true;run(65000,500);touch(2000,1500);return touch_long_action.calls==1?0:1;}
if(scenario=="overlong") {touch(4000,1500);return touch_power_action.calls==0&&touch_long_action.calls==0?0:1;}
if(scenario=="first_level") {low_level.state=true;power_switch.state=true;run(2500,630);touch(650,1500,180,630);return touch_power_action.calls==1?0:1;}
if(scenario=="first_level_45s") {low_level.state=true;power_switch.state=true;run(45000,630);touch(650,1500,180,630);return touch_power_action.calls==1?0:1;}
if(scenario=="predicted_offset") {low_level.state=true;power_switch.state=true;run(2500,630);touch(650,1500,180,630);return touch_power_action.calls==1?0:1;}
if(scenario=="relay_transient") {low_level.state=true;power_switch.state=true;run(400,780);run(65000,630);return touch_power_action.calls==0&&touch_long_action.calls==0?0:1;}
if(scenario=="manual_recovery") {bs_manual_recovery_request=true;run(4000,500);return !bs_manual_recovery_request&&touch_power_action.calls==0?0:1;}
return 2;
}
