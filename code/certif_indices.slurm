#!/bin/bash
#SBATCH --job-name=indices-Mk
#SBATCH --partition=cpu
#SBATCH -A crref
#SBATCH --array=0-63
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=4G
#SBATCH --time=24:00:00
#SBATCH --output=logs/indices_%A_%a.out
#SBATCH --error=logs/indices_%A_%a.err

# Indices de fusion (a_k, b_k) des M_k, k pairs de K1 à K2, en 64 parties entrelacées.
set -euo pipefail
cd "${SLURM_SUBMIT_DIR}"
export PYTHONUNBUFFERED=1
K1=${K1:-2}
K2=${K2:-20000}
python3 certif_indices.py "$K1" "$K2" 64 "${SLURM_ARRAY_TASK_ID}"
