import pathlib,subprocess,re
p=pathlib.Path(__file__).resolve().parent
for lamp in ['bs_lamp','ms_side_touch_lamp','master_bedroom_lamp','comp_room_lamp']:
 subprocess.run(['python',str(p/'build_harness.py'),lamp],check=True)
 scale=re.search(r"touch_raw_scale:\s*'?(\d+)",(p.parent/'reference'/f'{lamp}.yaml').read_text()).group(1)
 subprocess.run(['g++','-std=c++17','-O2',f'-DTOUCH_RAW_SCALE={scale}',str(p/'persistence_tests.cpp'),'-o',str(p/'persistence_tests')],check=True)
 for case in ['off_only','startup_on','restored','first_level','drift','add_preserve','ready_log','diagnostic','diagnostic_restore']:
  if lamp=='comp_room_lamp' and case=='add_preserve':
   print('SKIP',lamp,case,'single ON level',flush=True); continue
  subprocess.run([str(p/'persistence_tests'),case],check=True); print('PASS',lamp,case,flush=True)
