import pathlib,subprocess,re
p=pathlib.Path(__file__).resolve().parent
for lamp in ['bs_lamp','ms_side_touch_lamp','master_bedroom_lamp','comp_room_lamp']:
 subprocess.run(['python',str(p/'build_harness.py'),lamp],check=True)
 scale=re.search(r"touch_raw_scale:\s*'?(\d+)",(p.parent/'reference'/f'{lamp}.yaml').read_text()).group(1)
 subprocess.run(['g++','-std=c++17','-O2',f'-DTOUCH_RAW_SCALE={scale}',str(p/'peak_tests.cpp'),'-o',str(p/'peak_tests')],check=True)
 for case in ['normal','blocked']:
  subprocess.run([str(p/'peak_tests'),case],check=True);print('PASS',lamp,case,flush=True)
