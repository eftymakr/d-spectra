#!/bin/bash
# 11-28: relevance_only and fixed_k stopped in claim_coverage on 11-27 23:25 with a vLLM server
# error ("could not broadcast input array from shape (519,) into shape (512,)"), both at the same
# moment; nugget coverage, reference coverage and citation precision were already written.
# Here: restart the judge and rerun only the two missing metrics for those two systems, one
# system at a time. Progress in judge_fix.progress, ends with JUDGEFIX2 DONE.
cd /home/eftychia/Spectra/judge || exit 1
P=judge_fix.progress
nohup bash serve_judge.sh > vllm_fix3.log 2>&1 < /dev/null &
n=0; until curl -s -m 5 http://127.0.0.1:8011/v1/models | grep -q llama; do sleep 15; n=$((n+1)); [ $n -gt 120 ] && { echo "JUDGE SERVER FAILED TO START (chain3) $(date +%m-%d_%H:%M)" >> $P; exit 1; }; done
pgrep -f "relay.py" > /dev/null || { nohup vllm-env/bin/python relay.py > relay_fix2.log 2>&1 < /dev/null & sleep 5; }
echo "chain3 (rerun 11-29, max-seq-len-to-capture 12288): judge up $(date +%m-%d_%H:%M)" >> $P
for m in relevance_only fixed_k; do
  EVALS="claim_coverage coverage_relevance_rate" ./run_judge.sh /home/eftychia/Spectra/judge/writer_fix/s0/$m /home/eftychia/Spectra/judge/results/writerfix_s0/$m $(seq 20 62) > logs_judgefix3_$m.log 2>&1
  echo "$m claim coverage + coverage relevance exit $? $(date +%m-%d_%H:%M)" >> $P
done
for p in $(pgrep -f "Meta-Llama-3.1-70B-Instruct-GPTQ-INT4"); do kill $p; done
echo "JUDGEFIX2 DONE $(date +%m-%d_%H:%M)" >> $P
