#!/bin/bash
# Usage: run_all.sh <cp2k.psmp> <output folder> <cores> [name filter]
# Runs every case of inputs/cases.txt once in <output folder>/<case>; finished cases are not run again.
BIN=$1; OUT=$2; CORES=$3; FILTER=${4:-.}
HERE=$(cd "$(dirname "$0")" && pwd)
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 BIN OUT HERE
mkdir -p "$OUT"
one_case() {
  name=$1; ranks=$2
  grep -q "PROGRAM ENDED" "$OUT/$name/run.out" 2>/dev/null && exit 0
  mkdir -p "$OUT/$name"; cp "$HERE/inputs/$name/"* "$OUT/$name/"; cd "$OUT/$name" || exit 1
  start=$(date +%s)
  nice -n 10 timeout 3000 mpirun --bind-to none -n "$ranks" "$BIN" -i run.inp -o run.out > run.err 2>&1
  echo "$name exit $? $(( $(date +%s) - start )) s" >> "$OUT/wall_times.txt"
}
export -f one_case
grep -E "$FILTER" "$HERE/inputs/cases.txt" | xargs -r -P "$CORES" -L 1 bash -c 'one_case "$0" "$1"'
echo ALL_CASES_DONE >> "$OUT/wall_times.txt"
