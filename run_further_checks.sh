#!/bin/bash
# Usage: run_further_checks.sh <cp2k.psmp> <output folder> <cores>
# Runs inputs_further_checks; restart_*_continued continues the 200-step runs from their restart file.
BIN=$1; OUT=$2; CORES=$3
HERE=$(cd "$(dirname "$0")" && pwd)
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 BIN
mkdir -p "$OUT"; cp -r "$HERE"/inputs_further_checks/* "$OUT/"; cd "$OUT" || exit 1
run_folders() { xargs -P "$CORES" -I{} bash -c 'cd {} && nice -n 10 mpirun --bind-to none -n 1 "$BIN" -i run.inp -o run.out > run.err 2>&1'; }
ls "$HERE/inputs_further_checks" | run_folders
for first in restart_*_200steps; do
  next=${first%_200steps}_continued; mkdir -p "$next"
  cp "$first"/run-1.restart "$next"/run.inp; cp "$first"/PIGLET_P12_300K "$next"/ 2>/dev/null
done
ls -d restart_*_continued | run_folders
