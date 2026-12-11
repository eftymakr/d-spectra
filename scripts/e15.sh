#!/bin/bash
# E15 (query-anchored mode weights, pseudo-relevance feedback) on the three
# search seeds, CPU, and the beta-ceiling check on GPU 1: eta = 0 and d_ev = 8
# refits of the 20 design queries with beta_max = 20 (seed 0, 6,000 epochs).
#
# Rules, written before any result. E15: per family (qmodes on r, qmodes on
# the link score, prf, sprf) the configuration with the highest mean recall at
# B = kept on the 20 design queries of seed 0 is reported on the 43 held-out
# queries, seed-averaged, with Holm over its comparisons against the frozen
# methods (usvt_cocite_rel, scocite_rel, qlink_rel, dspectra); ties: B = 20,
# then the first in sorted order. Beta check: a fixed comparison of beta,
# d_ev, training NLL and design recall against the beta_max = 5 fits.
cd /home/eftychia/Spectra/d-spectra || exit 1
S=/tmp/claude-1019/-home-eftychia-Spectra/18196075-5232-4277-9254-16a13fe9b9fa/scratchpad
export OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
(
  export CUDA_VISIBLE_DEVICES=1
  for k in $(seq 0 5); do
    nice -n 19 .venv/bin/python scripts/fit_variants.py --pools pools/final_r2_s0 --only pools/qwen3-8b-awq_k50 \
      --graphs data/graphs_small --worker $k/6 --out results/e15_beta20 --fits d8 eta0 --beta_max 20 \
      > logs/e15_beta_$k.log 2>&1 < /dev/null &
  done
  wait
  nice -n 19 .venv/bin/python scripts/pilot_selection.py --graphs data/graphs_small --emb_dir data/embeddings_small \
    --operators results/e15_beta20/operators --kept_dir outputs/dsbase_final/s0 --out results/e15_beta20 \
    --evaluate --variants > logs/e15_beta_eval.log 2>&1
  echo "$(ls results/e15_beta20/operators | grep -c '^[0-9.]*json$') $(date +%m-%d_%H:%M)" > $S/e15_beta.DONE
) &
for s in 0 1 2; do
  if [ $s = 0 ]; then G=data/graphs_small; E=data/embeddings_small; O=results/e8_small/operators
  else G=data/graphs_s$s; E=data/embeddings_s$s; O=results/e10_s$s/operators; fi
  nice -n 19 .venv/bin/python scripts/variants_e15.py --graphs $G --emb_dir $E --operators $O \
    --kept_dir outputs/dsbase_final/s$s --out results/e15_s$s > logs/e15_s$s.log 2>&1 &
done
wait
echo "$(date +%m-%d_%H:%M)" > $S/e15.DONE
