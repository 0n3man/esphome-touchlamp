#include "generated_engine.cpp"
void run(unsigned ms,float v){for(unsigned i=0;i<ms;i+=50){clock_ms+=50;touch_sensor_obj.value=v*TOUCH_RAW_SCALE;tick();}}
int main(int argc,char**argv){int sign=atoi(argv[1]);bool on=atoi(argv[2]);run(65000,500);if(on){low_level.state=true;power_switch.state=true;run(65000,500);}bs_off_min_peak.state=140;bs_on_min_peak.state=140;
for(int i=0;i<400;i++){run(50,500+sign*100);if(touch_state_code!=0)return 1;}
if(touch_power_action.calls||touch_long_action.calls)return 2;
run(650,500+sign*240);run(3500,500);if(touch_power_action.calls!=1||touch_long_action.calls)return 3;
run(650,500+sign*100);run(1600,500+sign*240);run(3500,500);if(touch_long_action.calls!=1)return 4;
return 0;}
