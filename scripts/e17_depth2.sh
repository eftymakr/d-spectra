#!/bin/bash
# E17: depth-2 graphs (seed-0 pools). One-hop graphs as E6 (250 references,
# 130 citers) plus the 2,500 references most cited by the first-hop papers,
# so about 3,000 nodes. Then embeddings, eta = 0 fits (rank 32, 6,000 epochs,
# fit seed 0), evaluations, and the d_ev = 8 search last. GPU 1 only, nice 19.
#
# Rules, written before any result: fixed comparisons, depth 2 vs depth 1
# (results/e8_small, e11, e13_s0), same method, held-out 43 queries, recall
# at B = kept, paired Wilcoxon with Holm over {USVT co-citation + relevance,
# SPECTRA co-citation + relevance, query link + relevance, USVT, relevance
# only, D-SPECTRA}; plus the share of human-cited references reachable.
# Single search seed (0). E11/E13's frozen configurations are reused as is.
cd /home/eftychia/Spectra/d-spectra || exit 1
S=/tmp/claude-1019/-home-eftychia-Spectra/18196075-5232-4277-9254-16a13fe9b9fa/scratchpad
export OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
G=data/graphs_d2; E=data/embeddings_d2; O=results/e17_d2; K=outputs/dsbase_final/s0; P=pools/final_r2_s0
nice -n 19 .venv/bin/python scripts/build_pool_expanded.py --pools $P --out $G --n_refs2 2500 > logs/e17_build.log 2>&1
echo "$(ls $G | wc -l) $(date +%m-%d_%H:%M)" > $S/e17_build.DONE
export CUDA_VISIBLE_DEVICES=1
nice -n 19 .venv/bin/python scripts/pilot_selection.py --graphs $G --emb_dir $E --embed > logs/e17_embed.log 2>&1
echo "$(ls $E | wc -l) $(date +%m-%d_%H:%M)" > $S/e17_embed.DONE
N=6
for k in $(seq 0 $((N-1))); do
  nice -n 19 .venv/bin/python scripts/fit_variants.py --pools $P --graphs $G --worker $k/$N --out $O --fits eta0 \
    > logs/e17_fit_$k.log 2>&1 < /dev/null &
done
wait
echo "$(ls $O/operators | grep -c '^[0-9.]*json$') $(date +%m-%d_%H:%M)" > $S/e17_fit_eta0.DONE
nice -n 19 .venv/bin/python scripts/pilot_selection.py --graphs $G --emb_dir $E --operators $O/operators --kept_dir $K \
  --out $O --evaluate --variants > logs/e17_eval.log 2>&1
nice -n 19 .venv/bin/python scripts/variants_e11.py --graphs $G --emb_dir $E --operators $O/operators --kept_dir $K \
  --out $O/e11 > logs/e17_e11.log 2>&1
echo "$(date +%m-%d_%H:%M)" > $S/e17_eval_eta0.DONE
# d_ev = 8 search (adds the d8 fit next to eta0; fit_variants skips queries already done, so use a second folder)
for k in $(seq 0 $((N-1))); do
  nice -n 19 .venv/bin/python scripts/fit_variants.py --pools $P --graphs $G --worker $k/$N --out ${O}_d8 --fits d8 eta0 \
    > logs/e17_fitd8_$k.log 2>&1 < /dev/null &
done
wait
echo "$(ls ${O}_d8/operators | grep -c '^[0-9.]*json$') $(date +%m-%d_%H:%M)" > $S/e17_fit_d8.DONE
nice -n 19 .venv/bin/python scripts/pilot_selection.py --graphs $G --emb_dir $E --operators ${O}_d8/operators --kept_dir $K \
  --out ${O}_d8 --evaluate --variants > logs/e17_eval_d8.log 2>&1
nice -n 19 .venv/bin/python scripts/variants_e13.py --graphs $G --emb_dir $E --operators ${O}_d8/operators --kept_dir $K \
  --out ${O}_d8/e13 > logs/e17_e13.log 2>&1
echo "$(date +%m-%d_%H:%M)" > $S/e17_eval_d8.DONE
