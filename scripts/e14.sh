#!/bin/bash
# E14: SPECTRA's own capacity rule. Each query's d_ev target is fixed from the
# graph baselines' effective ranks (no validation or test data): tmin = the
# minimum of USVT and raw SVD at the rank cap (in practice USVT's), tmed = their
# median. Fit seed 0, rank 32, 6,000 epochs, every search seed; starts when the
# core QR-fix refits are done and shares GPU 1 with the ablation refits.
#
# Analysis rules, written down before any results: D-SPECTRA's greedy F(S)
# (alpha 0.5, gamma 5) on each fit; recall at B = kept, averaged over search
# seeds per query; held-out 43 queries; paired Wilcoxon, Holm over the
# family {tmin, tmed} x {relevance only, USVT, D-SPECTRA d_ev 8, eta = 0}.
# tmin is the primary setting; design-split numbers are reported alongside.
cd /home/eftychia/Spectra/d-spectra || exit 1
S=/tmp/claude-1019/-home-eftychia-Spectra/18196075-5232-4277-9254-16a13fe9b9fa/scratchpad
N=6
export CUDA_VISIBLE_DEVICES=1 OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
while [ ! -f $S/qrfix_s2.DONE ]; do sleep 60; done
for s in 0 1 2; do
  if [ $s = 0 ]; then G=data/graphs_small; else G=data/graphs_s$s; fi
  for k in $(seq 0 $((N-1))); do
    nice -n 19 .venv/bin/python scripts/fit_variants.py --pools pools/final_r2_s$s --graphs $G \
      --worker $k/$N --out results/e14_s$s --fits tmin tmed > logs/e14_s${s}_$k.log 2>&1 < /dev/null &
  done
  wait
  echo "$(ls results/e14_s$s/operators | grep -c '^[0-9.]*json$') $(date +%m-%d_%H:%M)" > $S/e14_fit_s$s.DONE
done
for s in 0 1 2; do
  if [ $s = 0 ]; then G=data/graphs_small; E=data/embeddings_small; else G=data/graphs_s$s; E=data/embeddings_s$s; fi
  OMP_NUM_THREADS=2 nice -n 19 .venv/bin/python scripts/pilot_selection.py --graphs $G --emb_dir $E \
    --operators results/e14_s$s/operators --kept_dir outputs/dsbase_final/s$s --out results/e14_s$s \
    --evaluate > logs/e14_eval_s$s.log 2>&1
  echo "$? $(date +%m-%d_%H:%M)" > $S/e14_eval_s$s.DONE
done
