#!/usr/bin/env bash
# Serial baseline regression wrapper; no firmware edits or reference synchronization.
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
if (($# == 0)); then set -- behavior persistence responsiveness away peak onset static; fi
for suite in "$@"; do
 case "$suite" in behavior|persistence|responsiveness|away|peak|onset|static) ;; *) echo "Unknown suite: $suite"; exit 2;; esac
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
for suite in "$@"; do
 case "$suite" in
 behavior) expected=196;; persistence) expected=35;; responsiveness) expected=31;; away) expected=40;; peak) expected=8;; onset) expected=16;; static) expected=29;; esac
 if [[ $suite == static ]]; then cmd=("$python_bin" -m pytest -q tests); else cmd=("$python_bin" -u "native/run_$suite.py"); fi
 printf '%q ' "${cmd[@]}" > "$out/$suite.command.txt"; printf '\n' >> "$out/$suite.command.txt"
 start=$SECONDS
 "${cmd[@]}" 2>&1 | tee "$out/$suite.txt"
 statuses=("${PIPESTATUS[@]}"); rc=${statuses[0]}; ((statuses[1] == 0)) || rc=2
 if [[ $suite == static ]]; then observed=$(grep -oE '[0-9]+ passed' "$out/$suite.txt" | tail -1 | cut -d' ' -f1); else observed=$(awk '$1=="PASS" || $NF=="PASS" {n++} END {print n+0}' "$out/$suite.txt"); fi
 observed=${observed:-0}
 printf '%s\t%s\t%s\t%s\t%s\n' "$suite" "$expected" "$observed" "$rc" "$((SECONDS-start))" | tee -a "$out/summary.tsv"
 if [[ $rc != 0 || $observed != "$expected" ]]; then failed=1; echo "Stopped: $suite failed or count mismatch. Investigate $out"; break; fi
done
cat "$out/summary.tsv"
echo "Results: $out"
exit "$failed"
