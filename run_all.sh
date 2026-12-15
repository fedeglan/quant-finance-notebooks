#!/usr/bin/env bash
# Execute the research notebooks end to end, in place, so that saved outputs match the code.
# Usage: ./run_all.sh [study ...]      (default: all seven research studies)
#        ./run_all.sh derivatives     (the five notebooks in derivatives-and-risk/)
# Each study's fetch_data.py (if any) is run first; it downloads public data into the study's data/ folder.
# Per-notebook wall-clock limit: NB_TIMEOUT seconds (default 28800 = 8 h; statarb takes about 1 h, chaos several hours).
set -u
cd "$(dirname "$0")"
PY="${PYTHON:-.venv/bin/python}"
NB_TIMEOUT="${NB_TIMEOUT:-28800}"
[ -x "$PY" ] || { echo "no $PY: run 'make env' first"; exit 2; }
PY="$(cd "$(dirname "$PY")" && pwd)/$(basename "$PY")"
# a kernel that points at this environment (nbconvert would otherwise pick any "python3" kernel on the machine)
"$PY" -m ipykernel install --prefix "$("$PY" -c 'import sys; print(sys.prefix)')" --name qfn --display-name "Python 3" >/dev/null 2>&1

# run_limited SECONDS CMD...: run CMD, kill it after SECONDS
run_limited() {
  "$PY" - "$@" <<'PYEOF'
import subprocess, sys
limit, cmd = int(sys.argv[1]), sys.argv[2:]
try:
    sys.exit(subprocess.run(cmd, timeout=limit).returncode)
except subprocess.TimeoutExpired:
    print(f"TIMEOUT after {limit} s"); sys.exit(124)
PYEOF
}

execute() {  # execute DIR NOTEBOOK
  (cd "$1" && run_limited "$NB_TIMEOUT" "$ROOT_PY" -m nbconvert --to notebook --execute --inplace \
      --ExecutePreprocessor.timeout=-1 --ExecutePreprocessor.kernel_name=qfn "$2")
}
ROOT_PY="$PY"

STUDIES=("$@")
if [ ${#STUDIES[@]} -eq 0 ]; then
  STUDIES=(alpha-decay carry-regime-shift causal-factor-investing kalshi-vs-vix statarb-portfolio-optimization chaos-in-markets seasonal-anomalies)
fi
status=0
for s in "${STUDIES[@]}"; do
  echo "=== $s"
  start=$(date +%s)
  if [ "$s" = "derivatives" ]; then
    for nb in derivatives-and-risk/*.ipynb; do
      if execute derivatives-and-risk "$(basename "$nb")"; then echo "PASS $nb"; else echo "FAIL $nb"; status=1; fi
    done
    continue
  fi
  dir="research/$s"
  if [ -f "$dir/fetch_data.py" ]; then
    (cd "$dir" && "$ROOT_PY" fetch_data.py) || { echo "FAIL (fetch) $s"; status=1; continue; }
  fi
  if execute "$dir" notebook.ipynb; then
    echo "PASS $s ($(( $(date +%s) - start )) s)"
  else
    echo "FAIL $s ($(( $(date +%s) - start )) s)"; status=1
  fi
done
exit $status
