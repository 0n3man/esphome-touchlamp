import pathlib,subprocess,re
p=pathlib.Path(__file__).resolve().parent
for lamp in ['bs_lamp','ms_side_touch_lamp','master_bedroom_lamp','comp_room_lamp']:
 subprocess.run(['python',str(p/'build_harness.py'),lamp],check=True)
 scale=re.search(r"touch_raw_scale:\s*'?(\d+)",(p.parent/'reference'/f'{lamp}.yaml').read_text()).group(1)
 subprocess.run(['g++','-std=c++17','-O2',f'-DTOUCH_RAW_SCALE={scale}',str(p/'onset_tests.cpp'),'-o',str(p/'onset_tests')],check=True)
 for sign in ['1','-1']:
  for on in ['0','1']:
   subprocess.run([str(p/'onset_tests'),sign,on],check=True);print('PASS',lamp,sign,on,flush=True)
