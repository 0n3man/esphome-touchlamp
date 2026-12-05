#!/usr/bin/env bash
# Serial regression wrapper; no firmware edits or reference synchronization.
set -uo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")" || exit 1
root=$PWD
unset TOUCH_CANDIDATE
python_bin=${PYTHON:-python3}
command -v "$python_bin" >/dev/null && command -v g++ >/dev/null || { echo 'Python and g++ required'; exit 2; }
# Existing runners invoke both python and python3; use the activated venv.
command -v python >/dev/null || { echo 'Activate the Python virtual environment first'; exit 2; }
"$python_bin" -c 'import yaml, pytest' || exit 2
for f in packages/touch_engine_adaptive.yaml bs_lamp.yaml ms_side_touch_lamp.yaml master_bedroom_lamp.yaml comp_room_lamp.yaml; do
  cmp -s "$f" "regression/reference/$f" || { echo "Reference mismatch: $f; review and synchronize deliberately"; exit 2; }
done
baseline=(behavior persistence responsiveness away peak onset static)
supplemental=(master-cutoff off-gate persistence-status stepped-field simple-field
              waveform reference-correction first-visit off-follow-through simple-advisory engine-isolation entity-categories guided-touch)
if (($# == 0)); then
 set -- "${baseline[@]}"
elif [[ $# == 1 && $1 == --full ]]; then
 set -- "${baseline[@]}" "${supplemental[@]}"
elif [[ $# == 1 && $1 == --help ]]; then
 printf 'Usage: %s [--full | SUITE ...]\n' "${0##*/}"
 printf 'Baseline suites: %s\nSupplemental suites: %s\n' "${baseline[*]}" "${supplemental[*]}"
 exit 0
fi
valid_suites=" ${baseline[*]} ${supplemental[*]} "
for suite in "$@"; do
 [[ -n $suite && $suite != *[[:space:]]* && $valid_suites == *" $suite "* ]] ||
   { echo "Unknown suite: $suite"; exit 2; }
done
mkdir -p regression/fresh-results
out=$(mktemp -d "$root/regression/fresh-results/$(date -u +%Y%m%dT%H%M%SZ)-XXXXXX") || exit 2
{
 date -u; "$python_bin" --version; g++ --version; git rev-parse HEAD 2>/dev/null || true
 sha256sum packages/touch_engine_adaptive.yaml regression/reference/packages/touch_engine_adaptive.yaml *_lamp.yaml
} > "$out/environment.txt" 2>&1
printf 'suite\texpected\tobserved\texit\tseconds\n' > "$out/summary.tsv"
cd regression || exit 2
failed=0
fixtures=fixtures/waveforms
for suite in "$@"; do
 count_method=pass
 cmd=("$python_bin" -u "native/run_$suite.py")
 case "$suite" in
 behavior) expected=196;;
 persistence) expected=35;;
 responsiveness) expected=31;;
 away) expected=40;;
 peak) expected=8;;
 onset) expected=16;;
 static) expected=29; count_method=pytest; cmd=("$python_bin" -m pytest -q tests);;
 master-cutoff) expected=10; cmd=("$python_bin" -u native/run_master_cutoff.py);;
 off-gate) expected=2; cmd=("$python_bin" -u native/run_off_gate_diagnostic.py);;
 persistence-status) expected=2; cmd=("$python_bin" -u native/run_persistence_status.py);;
 stepped-field)
   expected=86; count_method=runner
   cmd=("$python_bin" -u native/run_stepped_off.py
        --master "$fixtures/master-stepped.txt" --latest-master "$fixtures/master-arduino.txt"
        --bs "$fixtures/bs-waveform-a.txt" "$fixtures/bs-waveform-b.txt" "$fixtures/bs-simple.txt");;
 simple-field)
   expected=59; count_method=runner
   cmd=("$python_bin" -u native/run_simple_detector.py
        --field "$fixtures/bs-waveform-a.txt" "$fixtures/bs-waveform-b.txt");;
 waveform) expected=5;;
 reference-correction) expected=13; cmd=("$python_bin" -u native/run_reference_correction.py);;
 first-visit) expected=15; cmd=("$python_bin" -u native/run_first_visit.py);;
 off-follow-through) expected=10; cmd=("$python_bin" -u native/run_off_follow_through.py);;
 simple-advisory) expected=7; cmd=("$python_bin" -u native/run_simple_advisory.py);;
 engine-isolation) expected=3; cmd=("$python_bin" -u native/run_engine_isolation.py);;
 entity-categories) expected=4; cmd=("$python_bin" -u native/run_entity_categories.py);;
 guided-touch) expected=6; cmd=("$python_bin" -u native/run_guided_touch.py);;
 esac
 printf '%q ' "${cmd[@]}" > "$out/$suite.command.txt"; printf '\n' >> "$out/$suite.command.txt"
 start=$SECONDS
 "${cmd[@]}" 2>&1 | tee "$out/$suite.txt"
 statuses=("${PIPESTATUS[@]}"); rc=${statuses[0]}; ((statuses[1] == 0)) || rc=2
 case "$count_method" in
 pytest) observed=$(grep -oE '[0-9]+ passed' "$out/$suite.txt" | tail -1 | cut -d' ' -f1);;
 runner) observed=$(awk '/^[0-9]+ checks passed$/ {count=$1} END {print count+0}' "$out/$suite.txt");;
 pass) observed=$(awk '$1=="PASS" || $NF=="PASS" {n++} END {print n+0}' "$out/$suite.txt");;
 esac
 observed=${observed:-0}
 printf '%s\t%s\t%s\t%s\t%s\n' "$suite" "$expected" "$observed" "$rc" "$((SECONDS-start))" | tee -a "$out/summary.tsv"
 if [[ $rc != 0 || $observed != "$expected" ]]; then failed=1; echo "Stopped: $suite failed or count mismatch. Investigate $out"; break; fi
done
cat "$out/summary.tsv"
echo "Results: $out"
exit "$failed"
