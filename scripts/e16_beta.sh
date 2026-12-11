#!/bin/bash
# E16: the beta ceiling. Refit every query on all three search seeds with
# beta_max = 20 (fit seed 0, rank 32, 6,000 epochs; eta = 0, d_ev = 8, and the
# held-out-link fit so held-out AUC can be compared), then the same evaluations
# as the beta_max = 5 fits. GPU 1 only, nice 19.
#
# Rule, written before any held-out result: a fixed comparison, beta_max 20 vs
# 5, same method, held-out 43 queries, seed-averaged recall at B = kept, Holm
# over {D-SPECTRA, eta = 0, query link + relevance, SPECTRA co-citation + rel}.
# Held-out citation AUC (10% links) is compared the same way.
cd /home/eftychia/Spectra/d-spectra || exit 1
S=/tmp/claude-1019/-home-eftychia-Spectra/18196075-5232-4277-9254-16a13fe9b9fa/scratchpad
N=6
export CUDA_VISIBLE_DEVICES=1 OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
for s in 0 1 2; do
  if [ $s = 0 ]; then G=data/graphs_small; E=data/embeddings_small; else G=data/graphs_s$s; E=data/embeddings_s$s; fi
  O=results/e16_beta20_s$s
  for k in $(seq 0 $((N-1))); do
    nice -n 19 .venv/bin/python scripts/fit_variants.py --pools pools/final_r2_s$s --graphs $G --worker $k/$N \
      --out $O --fits d8 eta0 cv --beta_max 20 > logs/e16_s${s}_$k.log 2>&1 < /dev/null &
  done
  wait
  echo "$(ls $O/operators | grep -c '^[0-9.]*json$') $(date +%m-%d_%H:%M)" > $S/e16_fit_s$s.DONE
  K=outputs/dsbase_final/s$s
  nice -n 19 .venv/bin/python scripts/pilot_selection.py --graphs $G --emb_dir $E --operators $O/operators \
    --kept_dir $K --out $O --evaluate --variants > logs/e16_eval_s$s.log 2>&1
  nice -n 19 .venv/bin/python scripts/variants_e11.py --graphs $G --emb_dir $E --operators $O/operators \
    --kept_dir $K --out $O/e11 > logs/e16_e11_s$s.log 2>&1
  nice -n 19 .venv/bin/python scripts/variants_e13.py --graphs $G --emb_dir $E --operators $O/operators \
    --kept_dir $K --out $O/e13 > logs/e16_e13_s$s.log 2>&1
  echo "$(date +%m-%d_%H:%M)" > $S/e16_eval_s$s.DONE
done
