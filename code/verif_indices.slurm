#!/bin/bash
#SBATCH --job-name=verif-indices
#SBATCH --partition=cpu
#SBATCH -A crref
#SBATCH --array=0-255
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=2G
#SBATCH --time=24:00:00
#SBATCH --output=logs/verifpart_%A_%a.out
#SBATCH --error=logs/verifpart_%A_%a.err

# Vérification indépendante des indices (a_k, b_k), répartie sur NP tâches entrelacées.
# NP doit être égal au nombre de tâches du tableau (--array=0-(NP-1)).
set -euo pipefail
cd "${SLURM_SUBMIT_DIR}"
export PYTHONUNBUFFERED=1
NP=${NP:-256}
python3 verif_indices.py --part "$NP" "${SLURM_ARRAY_TASK_ID}" logs/indices_*.out
