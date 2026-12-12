#!/bin/bash
# Search seed 1 through the corrected writer and the local judge (d-spectra/rules/seed1_fix_rules.md).
# Writer: the 43 held-out queries (rows 20-62) of the eight systems, two passes (the second retries
# failures; finished reports are skipped). Judge: five metrics, two systems at a time, then a
# repair pass for any metric that is missing. Servers are started here and stopped by their PIDs;
# every wait names the PIDs it waits for (a bare wait would also wait for the servers).
# GPU 1 only. Progress: seed1_fix.progress, ends with SEED1FIX DONE.
cd /home/eftychia/Spectra/judge || exit 1
R=/home/eftychia/Spectra/d-spectra
P=seed1_fix.progress
SYS="dsbase_rerun fixed_k relevance_only dspectra cocite_rel usvt_cocite_rel qlink_rel oracle"
METRICS="nugget_coverage reference_coverage cite_p claim_coverage coverage_relevance_rate"
ONLY=$(ls $R/outputs/dsbase_final/s1 | grep -E '^0(2[0-9]|[3-5][0-9]|6[0-2])_')
[ $(echo "$ONLY" | wc -l) -eq 43 ] || { echo "expected 43 held-out folders, chain stopped" > $P; exit 1; }
echo "seed1 fix started $(date +%m-%d_%H:%M)" > $P

# ---- writer
if [ ! -f writer_fix/s1/.done ]; then
  nohup bash serve_qwen.sh > qwen_server_seed1fix.log 2>&1 < /dev/null &
  QPID=$!
  for i in $(seq 1 80); do sleep 15; curl -s -m 5 http://127.0.0.1:18013/v1/models | grep -q qwen3 && break; done
  curl -s -m 5 http://127.0.0.1:18013/v1/models | grep -q qwen3 || { echo "QWEN FAILED TO START $(date +%m-%d_%H:%M)" >> $P; kill $QPID; exit 1; }
  echo "writer server up (pid $QPID) $(date +%m-%d_%H:%M)" >> $P
  for pass in 1 2; do
    for m in $SYS; do
      sel=""; [ "$m" != dsbase_rerun ] && sel="--selections $R/selections/final/s1/$m.csv"
      ( export CUDA_VISIBLE_DEVICES="" OMP_NUM_THREADS=2 OPENAI_API_KEY=local HOSTED_VLLM_API_KEY=local HOSTED_VLLM_API_BASE=http://127.0.0.1:18013/v1
        nice -n 19 eval-env/bin/python run_writer.py --outputs $R/outputs/dsbase_final/s1 --pools $R/pools/final_r2_s1 \
          $sel --out writer_fix/s1/$m --only $ONLY > logs_writerfix_s1_${m}_p$pass.log 2>&1 )
      echo "s1 $m pass $pass: $(ls writer_fix/s1/$m 2>/dev/null | wc -l) reports, $(grep -c FAILED logs_writerfix_s1_${m}_p$pass.log) failed, $(grep -c 'truncated by the max_tokens' logs_writerfix_s1_${m}_p$pass.log) truncated $(date +%m-%d_%H:%M)" >> $P
    done
  done
  kill $QPID; for i in $(seq 1 30); do kill -0 $QPID 2>/dev/null || break; sleep 5; done
  touch writer_fix/s1/.done
  echo "WRITER DONE $(date +%m-%d_%H:%M)" >> $P
fi

# ---- judge
start_judge() {
  nohup bash serve_judge.sh > vllm_seed1fix.log 2>&1 < /dev/null &
  JPID=$!
  n=0; until curl -s -m 5 http://127.0.0.1:8011/v1/models | grep -q llama; do
    sleep 15; n=$((n+1))
    if [ $n -gt 160 ] || ! kill -0 $JPID 2>/dev/null; then echo "JUDGE SERVER FAILED TO START $(date +%m-%d_%H:%M)" >> $P; return 1; fi
  done
  if [ -z "$RPID" ] || ! kill -0 $RPID 2>/dev/null; then
    nohup vllm-env/bin/python relay.py > relay_seed1fix.log 2>&1 < /dev/null &
    RPID=$!; sleep 5
  fi
  echo "judge up (pid $JPID, relay $RPID) $(date +%m-%d_%H:%M)" >> $P
}
judge() {  # system, metrics..., log suffix in $TAG
  local m=$1; shift
  EVALS="$*" ./run_judge.sh /home/eftychia/Spectra/judge/writer_fix/s1/$m /home/eftychia/Spectra/judge/results/writerfix_s1/$m $(seq 20 62) > logs_judgefix_s1_${m}$TAG.log 2>&1
  echo "s1 $m judged ($*) exit $? $(date +%m-%d_%H:%M)" >> $P
}
missing() { local out=""; for k in $METRICS; do [ -f results/writerfix_s1/$1/$k/aggregated_results.csv ] || out="$out $k"; done; echo $out; }

sleep 20
start_judge || exit 1
TAG=""
for group in "dsbase_rerun oracle" "dspectra qlink_rel" "usvt_cocite_rel cocite_rel" "relevance_only fixed_k"; do
  kill -0 $JPID 2>/dev/null || { echo "judge server died, restarting $(date +%m-%d_%H:%M)" >> $P; sleep 30; start_judge || exit 1; }
  pids=""
  for m in $group; do
    need=$(missing $m); [ -z "$need" ] && continue
    judge $m $need & pids="$pids $!"
  done
  [ -n "$pids" ] && wait $pids
done
# repair passes: whatever is still missing, one system at a time
for rep in 1 2; do
  for m in $SYS; do
    need=$(missing $m); [ -z "$need" ] && continue
    kill -0 $JPID 2>/dev/null || { echo "judge server died, restarting $(date +%m-%d_%H:%M)" >> $P; sleep 30; start_judge || exit 1; }
    TAG="_repair$rep"; judge $m $need
  done
done
left=""; for m in $SYS; do need=$(missing $m); [ -n "$need" ] && left="$left $m:[$need]"; done
kill $JPID; [ -n "$RPID" ] && kill $RPID
echo "SEED1FIX DONE $(date +%m-%d_%H:%M) missing:${left:- none}" >> $P
