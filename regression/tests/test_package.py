"""Non-invasive release-contract tests for the exact supplied ESPHome YAML."""
from pathlib import Path
import re
import yaml
import pytest
ROOT=Path(__file__).resolve().parents[1]/'reference'
FILES=['bs_lamp.yaml','ms_side_touch_lamp.yaml','master_bedroom_lamp.yaml','comp_room_lamp.yaml']

def load(name):
    # ESPHome !include and !secret are intentionally treated as scalar placeholders.
    class Loader(yaml.SafeLoader):pass
    for tag in ('!include','!secret','!lambda'):
        Loader.add_constructor(tag,lambda loader,node:loader.construct_scalar(node))
    return yaml.load((ROOT/name).read_text(),Loader=Loader)

class UniqueLoader(yaml.SafeLoader):pass
def unique_mapping(loader,node):
    out={}
    for keynode,valnode in node.value:
        key=loader.construct_object(keynode)
        if key in out:raise AssertionError(f'duplicate YAML key {key!r} at line {keynode.start_mark.line+1}')
        out[key]=loader.construct_object(valnode)
    return out
UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,unique_mapping)
for tag in ('!include','!secret','!lambda'):
    UniqueLoader.add_constructor(tag,lambda loader,node:loader.construct_scalar(node))

def engine():return load('packages/touch_engine_adaptive.yaml')
def code():return engine()['interval'][0]['then'][0]['lambda']

@pytest.mark.parametrize('filename',FILES+['packages/touch_engine_adaptive.yaml'])
def test_yaml_no_duplicate_keys(filename):
    yaml.load((ROOT/filename).read_text(),Loader=UniqueLoader)
@pytest.mark.parametrize('filename',FILES)
def test_package_include(filename):
    assert load(filename)['packages']['touch_engine']=='packages/touch_engine_adaptive.yaml'
@pytest.mark.parametrize('filename',FILES)
def test_lamp_actions_and_switches(filename):
    cfg=load(filename)
    ids={x['id'] for x in cfg['script']}
    assert {'touch_power_action','touch_long_action'}<=ids
    assert cfg['switch'] and any(x.get('platform') in ('gpio','template') for x in cfg['switch'])
@pytest.mark.parametrize('filename',FILES)
def test_doubletap_2200(filename):
    assert str(load(filename)['substitutions']['touch_double_tap_window_ms'])=='2200'
@pytest.mark.parametrize('filename',FILES)
def test_web_internal_visible_and_sensor_log_filtered(filename):
    cfg=load(filename)
    assert cfg['web_server']['include_internal'] is True
    assert cfg['logger']['logs']['sensor'].upper()=='WARN'
    assert cfg['logger']['logs']['text_sensor'].upper()=='WARN'

def test_diagnostics_internal():
    cfg=engine()
    for section in ('sensor','text_sensor'):
        assert all(e.get('internal') is True for e in cfg.get(section,[]) if not e.get('id','').startswith(('touch_exp_','touch_recommended_'))),section
        assert all(e.get('internal') is True for e in cfg.get(section,[]) if e.get('id','').startswith('touch_exp_'))

def test_controls_remain_visible():
    cfg=engine()
    for section,ids in [('switch',['touch_double_tap_required','bs_touch_diagnostics']),('number',['bs_off_min_peak','bs_on_min_peak'])]:
        byid={e.get('id'):e for e in cfg[section]}
        for id in ids:
            assert id in byid
            assert byid[id].get('internal') is not True

def test_predictive_offsets_restored():
    globals={e['id']:e for e in engine()['globals']}
    for n in range(1,4):
        assert globals[f'touch_offset_level_{n}']['restore_value'] is True
    c=code()
    for token in ['learned_offset[4]','learned_valid[4]','offsets_loaded','last_offset_save[4]']:
        assert token in c

def test_double_tap_timing_and_rearm_contract():
    c=code()
    for token in ['DOUBLE_TIMEOUT','DOUBLE_SECOND_ONSET','DOUBLE_REARM_ONSET','DOUBLE_ACCEPT','second_tap_latched','pending_short_at = now','second_tap_gap']:
        assert token in c
    assert '1200U' in c and '150U' in c
    assert 'touch_start - pending_short_at' in c

def test_long_off_guard():
    c=code()
    assert 'LONG_OFF_BLOCKED' in c
    assert re.search(r'if\s*\(id\(touch_double_tap_required\)\.state\s*&&\s*relay_state\s*==\s*0\)',c)
    assert 'id(touch_long_action).execute();' in c

def test_normalization():
    c=code()
    assert 'touch_raw_scale' in c
    for name in FILES:
        assert float(load(name)['substitutions']['touch_raw_scale'])>0

def test_engine_loop_and_peak_decision():
    cfg=engine()
    assert cfg['interval'][0]['interval']=='50ms'
    c=code()
    for token in ['PEAK_CHECK','weak_off_short','required_peak','relative_release_since','minimum_touch_peak_positive','minimum_touch_peak_negative']:
        assert token in c

def test_tuning_controls_ranges():
    byid={e['id']:e for e in engine()['number']}
    assert (byid['bs_off_min_peak']['min_value'],byid['bs_off_min_peak']['max_value'])==(40,200)
    assert (byid['bs_on_min_peak']['min_value'],byid['bs_on_min_peak']['max_value'])==(40,150)
