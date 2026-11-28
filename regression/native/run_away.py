import pathlib,subprocess,re
p=pathlib.Path(__file__).resolve().parent
count=0;fail=[]
for lamp in ['bs_lamp','ms_side_touch_lamp','master_bedroom_lamp','comp_room_lamp']:
 subprocess.run(['python',str(p/'build_harness.py'),lamp],check=True)
 scale=re.search(r"touch_raw_scale:\s*'?(\d+)",(p.parent/'reference'/f'{lamp}.yaml').read_text()).group(1)
 subprocess.run(['g++','-std=c++17','-O2',f'-DTOUCH_RAW_SCALE={scale}',str(p/'away_tests.cpp'),'-o',str(p/'away_tests')],check=True)
 for case in ['off_short','off_long','off_double','reenable','pair_clear','disable_during','master_disable','on_short','on_long','on_double']:
  r=subprocess.run([str(p/'away_tests'),case]);count+=1;print(lamp,case,'PASS' if not r.returncode else 'FAIL',flush=True)
  if r.returncode:fail.append((lamp,case,r.returncode))
print(f'{count-len(fail)}/{count} passed; failures={fail}');raise SystemExit(bool(fail))
