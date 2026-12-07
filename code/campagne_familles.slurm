#!/bin/bash
#SBATCH --job-name=familles
#SBATCH --partition=cpu
#SBATCH -A crref
#SBATCH --array=0-63
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=4G
#SBATCH --time=24:00:00
#SBATCH --output=logs/fam_%x_%A_%a.out
#SBATCH --error=logs/fam_%x_%A_%a.err

# Familles minces, 64 parties entrelacées.
# Variables : MODE=mersenne (avec C, N1, N2) ou MODE=Mk (avec N1, N2 = K1, K2).
set -euo pipefail
cd "${SLURM_SUBMIT_DIR}"
export PYTHONUNBUFFERED=1
MODE=${MODE:-mersenne}
N1=${N1:-2}
N2=${N2:-5000}
if [ "$MODE" = "mersenne" ]; then
  python3 campagne_familles.py mersenne "${C:-1}" "$N1" "$N2" 64 "${SLURM_ARRAY_TASK_ID}"
else
  python3 campagne_familles.py Mk "$N1" "$N2" 64 "${SLURM_ARRAY_TASK_ID}"
fi
