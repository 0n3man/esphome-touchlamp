#include "generated_engine.cpp"
void run(unsigned ms,float v){for(unsigned i=0;i<ms;i+=50){clock_ms+=50;touch_sensor_obj.value=v*TOUCH_RAW_SCALE;tick();}}
void touch(float v){run(650,v);run(3500,500);}
int main(int argc,char**argv){std::string c=argv[1];run(65000,500);bs_off_min_peak.state=140;
if(c=="blocked")touch_power_on_enabled.state=false;
for(int i=0;i<22;i++)touch(750);
for(int i=0;i<6;i++)touch(620);
if(touch_recommended_off_peak.publications) return 1;
run(1800000-clock_ms+100,500);
printf("off=%f on=%f pubs=%u actions=%d\n",touch_recommended_off_peak.value,touch_recommended_on_peak.value,touch_recommended_off_peak.publications,touch_power_action.calls);
if(touch_recommended_off_peak.publications!=1||!std::isnan(touch_recommended_on_peak.value))return 2;
if(c=="blocked" && (!std::isnan(touch_recommended_off_peak.value)||touch_power_action.calls))return 3;
if(c=="normal" && (!std::isfinite(touch_recommended_off_peak.value)||touch_power_action.calls!=22))return 4;
run(1800000,500);if(touch_recommended_off_peak.publications!=1)return 5;
return 0;}
