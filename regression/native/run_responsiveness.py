import pathlib,subprocess,re
p=pathlib.Path(__file__).resolve().parent
failed=[]; count=0
for lamp in ['bs_lamp','ms_side_touch_lamp','master_bedroom_lamp','comp_room_lamp']:
 subprocess.run(['python',str(p/'build_harness.py'),lamp],check=True)
 scale=re.search(r"touch_raw_scale:\s*'?(\d+)",(p.parent/'reference'/f'{lamp}.yaml').read_text()).group(1)
 for suite,cases in [('responsiveness_tests',['early_double','early_shift','early_strong','early_weak','early_spike','early_persist']),('experiment_tests',['']),('weighted_tests',[''])]:
  if suite=='weighted_tests' and lamp=='comp_room_lamp':continue
  subprocess.run(['g++','-std=c++17','-O2',f'-DTOUCH_RAW_SCALE={scale}',str(p/(suite+'.cpp')),'-o',str(p/suite)],check=True)
  for case in cases:
   r=subprocess.run([str(p/suite),case]);count+=1
   print('PASS' if not r.returncode else 'FAIL',lamp,suite,case,r.returncode,flush=True)
   if r.returncode:failed.append((lamp,suite,case,r.returncode))
print(f'{count-len(failed)}/{count} passed; failures={failed}')
raise SystemExit(bool(failed))
