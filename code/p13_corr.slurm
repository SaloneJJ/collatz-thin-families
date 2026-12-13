#!/bin/bash
#SBATCH --job-name=p13-corr
#SBATCH --partition=cpu
#SBATCH -A crref
#SBATCH --array=0-223
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=4G
#SBATCH --time=24:00:00
#SBATCH --output=logs/p13_%A_%a.out
#SBATCH --error=logs/p13_%A_%a.err

# P13 : numérateurs exacts r_k = N m_h(k) pour k de 0 à M/2 (M = 2^(h-1)), découpés en autant de tranches que de tâches.
# Lancement : mkdir -p logs ; sbatch --export=ALL,H=21 p13_corr.slurm
# Reprise : relancer la même commande ; chaque tâche repart de la dernière ligne complète de son fichier.
# Pour changer le nombre de tâches : sbatch --array=0-399 --export=ALL,H=23 p13_corr.slurm
#   (ne pas changer le nombre de tâches entre deux lancements du même h : les tranches en dépendent).
set -euo pipefail
cd "${SLURM_SUBMIT_DIR}"
H=${H:?donner H, par exemple --export=ALL,H=21}
NT=${SLURM_ARRAY_TASK_COUNT}
I=${SLURM_ARRAY_TASK_ID}
KMAX=$(( (1 << (H - 2)) + 1 ))          # k de 0 à M/2 inclus
A=$(( KMAX * I / NT ))
B=$(( KMAX * (I + 1) / NT ))
DOS=p13_h${H}
mkdir -p "$DOS"
F="$DOS/r_h${H}_${A}_${B}.txt"
FAIT=0
if [ -f "$F" ]; then
    FAIT=$(grep -c -E '^[0-9]+ [0-9]+$' "$F" || true)
    grep -E '^[0-9]+ [0-9]+$' "$F" | head -n "$FAIT" > "$F.tmp" || true
    mv "$F.tmp" "$F"
fi
DEBUT=$(( A + FAIT ))
echo "h=$H tâche $I/$NT : k de $A à $B, reprise à $DEBUT"
if [ "$DEBUT" -lt "$B" ]; then
    ./corr_ntt2 "$H" "$DEBUT" "$B" "$F"
fi
echo "tranche terminée : $(wc -l < "$F") lignes sur $(( B - A ))"
