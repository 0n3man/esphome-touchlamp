#include "generated_engine.cpp"
#include <string>
void run(unsigned ms,float v){for(unsigned i=0;i<ms;i+=50){clock_ms+=50;touch_sensor_obj.value=v*TOUCH_RAW_SCALE;tick();}}
void touch(unsigned ms,unsigned gap=2500){run(ms,680);run(gap,500);}
int main(int argc,char**argv){std::string c=argv[1];run(65000,500);touch_power_on_enabled.state=false;
if(c=="off_short"){touch(650);return touch_power_action.calls==0&&touch_long_action.calls==0?0:1;}
if(c=="off_long"){touch(1800);return touch_power_action.calls==0&&touch_long_action.calls==0?0:2;}
if(c=="off_double"){touch_double_tap_required.state=true;touch(650,500);touch(650);return touch_power_action.calls==0?0:3;}
if(c=="reenable"){touch(650);touch_power_on_enabled.state=true;touch(650);return touch_power_action.calls==1?0:4;}
if(c=="pair_clear"){touch_power_on_enabled.state=true;touch_double_tap_required.state=true;touch(650,500);touch_power_on_enabled.state=false;run(100,500);touch_power_on_enabled.state=true;touch(650);return touch_power_action.calls==0?0:5;}
if(c=="disable_during"){touch_power_on_enabled.state=true;run(650,680);touch_power_on_enabled.state=false;run(2500,500);return touch_power_action.calls==0?0:6;}
if(c=="master_disable"){touch_power_on_enabled.state=true;touch_disabled.state=true;touch(650);return touch_power_action.calls==0?0:7;}
low_level.state=power_switch.state=true;run(65000,500);
if(c=="on_short"){touch(650);return touch_power_action.calls==1?0:8;}
if(c=="on_long"){touch(1800);return touch_long_action.calls==1?0:9;}
if(c=="on_double"){touch_double_tap_required.state=true;touch(650,500);touch(650);return touch_power_action.calls==1?0:10;}
return 99;}
