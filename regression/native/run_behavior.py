import subprocess,pathlib,sys,re,os
p=pathlib.Path(__file__).resolve().parent
root=p.parent
lamps=['bs_lamp','ms_side_touch_lamp','master_bedroom_lamp','comp_room_lamp']
cases=['first_level_1s','first_level_2s','first_level_marked','first_level_spike','idle','positive','negative','weak','double_single','double_timeout','double_pair','long_off_block','long_off_normal','long_on_double','overlong','first_level','first_level_45s','predicted_offset','relay_transient','manual_recovery','idle_jitter','isolated_spikes','slow_drift','idle_after_relay','double_two_separate','double_three_taps','off_block_early','on_short','repeat_short','post_recovery_short','negative_after_positive','positive_after_negative','pos_to_neg_2500','pos_to_neg_3500','neg_to_pos_2500','neg_to_pos_3500','double_gap_2000','double_gap_2400','first_level_5s','first_level_10s','first_level_20s','first_level_30s','predicted_offset_wrong','predicted_offset_revisit','relay_burst_no_touch','relay_jitter_no_touch','off_on_off_idle','recovery_during_relay','post_relay_45s_touch']
fail=[]
for lamp in lamps:
 subprocess.run(['python3',str(p/'build_harness.py'),lamp],check=True,capture_output=True,env=os.environ.copy())
 src=(root/'reference'/f'{lamp}.yaml').read_text()
 scale=int(re.search(r"touch_raw_scale:\s*'?(\d+)",src).group(1))
 subprocess.run(['g++','-std=c++17','-O2',f'-DTOUCH_RAW_SCALE={scale}',str(p/'behavior_tests.cpp'),'-o',str(p/'behavior_tests')],check=True,capture_output=True)
 for name in cases:
  r=subprocess.run([str(p/'behavior_tests'),name],capture_output=True,text=True)
  print(('PASS' if r.returncode==0 else 'FAIL'),lamp,name,r.stdout.strip(),r.stderr.strip())
  if r.returncode:fail.append((lamp,name))
print(f'{len(lamps)*len(cases)-len(fail)}/{len(lamps)*len(cases)} passed; failures={fail}')
sys.exit(bool(fail))
