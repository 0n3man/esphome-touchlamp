#include "generated_engine.cpp"
#include <string>
void run(unsigned ms,float v){for(unsigned i=0;i<ms;i+=50){clock_ms+=50;touch_sensor_obj.value=v*TOUCH_RAW_SCALE;tick();}}
int main(int argc,char**argv){std::string c=argv[1];run(65000,500);low_level.state=power_switch.state=true;run(65000,630);low_level.state=power_switch.state=false;
if(c=="early_double"){touch_double_tap_required.state=true;run(1100,500);return touch_state_code==4?0:1;}
if(c=="early_shift"){run(1100,580);return touch_state_code==4&&touch_power_action.calls==0?0:2;}
run(1100,500);if(touch_state_code!=0)return 3;
if(c=="early_strong"){run(650,780);run(1600,500);return touch_power_action.calls==1?0:4;}
if(c=="early_weak"){run(650,600);run(1600,500);return touch_power_action.calls==0?0:5;}
if(c=="early_spike"){run(50,780);run(1600,500);return touch_power_action.calls==0?0:6;}
if(c=="early_persist"){run(650000,500);return touch_initial_snapshots==1&&touch_persisted_off_anchor==500?0:7;}
return 9;}
