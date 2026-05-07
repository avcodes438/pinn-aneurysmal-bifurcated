#!/usr/bin/env bash
# Run every experiment in the paper sequentially.
# For parallel execution on a cluster, swap this for the SLURM job array
# in scripts/run_all_experiments.slurm.
set -euo pipefail

CASES=(
  "aneurysm_saccular_c0035"
  "aneurysm_saccular_c0067"
  "aneurysm_fusiform_aaa"
  "bifurcation_carotid"
  "bifurcation_iliac"
)

for case in "${CASES[@]}"; do
  echo "=== Training: ${case} ==="
  python vascupinn/scripts/train.py --config "configs/${case}.yaml"
done

echo "All experiments complete. Run scripts/generate_figures.py next."
