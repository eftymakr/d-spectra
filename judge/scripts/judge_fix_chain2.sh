#!/bin/bash
# Continuation of judge_fix_chain.sh (11-27). The first chain hung after its first group: a bare
# `wait` also waits for the judge server it had started in the background, which never exits.
# Here: the five remaining systems, waiting on the judge PIDs only. Document importance is left
# out of these runs (OpenAlex answered 429 for hours on 11-26; each failed lookup costs ~90 s of
# backoff) and is run separately afterwards, see d-spectra/rules/docimp_rules.md amendment 2.
cd /home/eftychia/Spectra/judge || exit 1
P=judge_fix.progress
curl -s -m 5 http://127.0.0.1:8011/v1/models | grep -q llama || { echo "JUDGE SERVER NOT UP, chain2 stopped $(date +%m-%d_%H:%M)" >> $P; exit 1; }
echo "chain2 started (first chain hung in wait since 11-26_19:01) $(date +%m-%d_%H:%M)" >> $P
judge() { EVALS="nugget_coverage reference_coverage cite_p claim_coverage coverage_relevance_rate" \
            ./run_judge.sh /home/eftychia/Spectra/judge/writer_fix/s0/$1 /home/eftychia/Spectra/judge/results/writerfix_s0/$1 $(seq 20 62) > logs_judgefix_$1.log 2>&1
          echo "$1 judged exit $? (no document importance) $(date +%m-%d_%H:%M)" >> $P; }
for group in "qlink_rel usvt_cocite_rel cocite_rel" "relevance_only fixed_k"; do
  pids=""
  for m in $group; do judge $m & pids="$pids $!"; done
  wait $pids
done
for p in $(pgrep -f "Meta-Llama-3.1-70B-Instruct-GPTQ-INT4"); do kill $p; done
echo "JUDGEFIX DONE $(date +%m-%d_%H:%M)" >> $P
