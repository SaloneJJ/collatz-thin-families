#!/bin/bash
#SBATCH --job-name=certif-Mk
#SBATCH --partition=cpu
#SBATCH -A crref
#SBATCH --array=0-63
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=4G
#SBATCH --time=24:00:00
#SBATCH --output=logs/certif_%A_%a.out
#SBATCH --error=logs/certif_%A_%a.err

# Certification directe des M_k pour les k pairs de K1 à K2, en 64 parties entrelacées.
set -euo pipefail
cd "${SLURM_SUBMIT_DIR}"
export PYTHONUNBUFFERED=1
K1=${K1:-6002}
K2=${K2:-20000}
python3 certif_directe.py "$K1" "$K2" 64 "${SLURM_ARRAY_TASK_ID}"
