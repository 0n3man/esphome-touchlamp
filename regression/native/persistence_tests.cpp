#include <string>
#include <iostream>
#include "generated_engine.cpp"
void run(unsigned ms,float raw){for(unsigned i=0;i<ms;i+=50){clock_ms+=50;touch_sensor_obj.value=raw*TOUCH_RAW_SCALE;tick();}}
int main(int argc,char**argv){std::string c=argv[1];touch_offset_level_1=touch_offset_level_2=touch_offset_level_3=99999;
if(c=="drift"||c=="add_preserve") {
touch_persisted_off_anchor=500;touch_offset_level_1=130;touch_offset_level_3=170;}
if(c=="diagnostic") {
run(65000,500); if(touch_pending_diagnostic!="OFF" || touch_learned_diagnostic.find("OFF 500.0 (verified)")==std::string::npos)return 20;
run(650000,500); if(touch_pending_diagnostic!="None")return 21;
low_level.state=power_switch.state=true;run(65000,630);
if(touch_pending_diagnostic!="L1" || touch_learned_diagnostic.find("L1 130.0 (pending save)")==std::string::npos)return 22;
low_level.state=power_switch.state=false;run(650000,500);
return touch_pending_diagnostic=="None" && touch_learned_diagnostic.find("L1 130.0 (verified)")!=std::string::npos?0:23;
}
if(c=="diagnostic_restore") {touch_persisted_off_anchor=500;touch_offset_level_1=130;run(65000,500);return touch_pending_diagnostic=="None" && touch_learned_diagnostic.find("L1 130.0 (restored)")!=std::string::npos?0:24;}
if(c=="ready_log") {run(65000,500);if(ready_logs!=1)return 9;low_level.state=power_switch.state=true;run(65000,630);if(ready_logs!=2)return 10;low_level.state=power_switch.state=false;run(65000,500);return ready_logs==3?0:11;}
if(c=="restored") {touch_persisted_off_anchor=500;touch_offset_level_1=130;}
if(c=="startup_on") {low_level.state=power_switch.state=true;run(65000,630);low_level.state=power_switch.state=false;}
if(c=="drift"||c=="add_preserve") {
run(650000,500); high_level.state=power_switch.state=true;run(65000,650);high_level.state=power_switch.state=false;
run(650000,c=="drift"?450:500);
if(c=="drift") {if(touch_initial_snapshots!=0||touch_offset_level_1!=130||touch_offset_level_3!=170||touch_persisted_off_anchor!=500)return 6;run(650000,500);return touch_offset_level_1==130&&touch_offset_level_3==170&&touch_routine_snapshots==0?0:8;}
return touch_initial_snapshots==1&&touch_offset_level_1==130&&touch_offset_level_3==170&&fabs(touch_offset_level_2-150)<2&&touch_persisted_off_anchor==500?0:7;
}
run(590000,500);if(c!="restored" && touch_initial_snapshots!=0)return 1;
run(30000,500);
if(c=="restored")return touch_initial_snapshots==0&&touch_offset_level_1==130?0:1;
if(touch_initial_snapshots!=1||fabs(touch_persisted_off_anchor-500)>1)return 2;
if(c=="off_only"||c=="startup_on")return 0;
low_level.state=power_switch.state=true;run(65000,630);low_level.state=power_switch.state=false;run(590000,500);if(touch_initial_snapshots!=1)return 3;run(30000,500);if(touch_initial_snapshots!=2||fabs(touch_offset_level_1-130)>2)return 4;
run(650000,500);return touch_initial_snapshots==2&&touch_routine_snapshots==0?0:5;}
