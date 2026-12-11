#!/bin/bash
# After chain3: redo every judge metric that is missing for any system (a run that
# crashed mid-way leaves the earlier metrics in place; --evals reruns only the rest).
# Uses the relay with the 1800 s timeout and transport-error retry; chain3's own relay
# never started (port 18012 was still held by the Nov 2 relay with the 600 s timeout).
# The depth-2 d_ev = 8 phase chain3 resumes at its end had already completed
# (e17_fit_d8.DONE / e17_eval_d8.DONE, 15:13 / 15:49), so it is stopped and not resumed.
cd /home/eftychia/Spectra/judge || exit 1
until grep -q "CHAIN3 DONE" e18.progress; do sleep 300; done
echo "chain4 started $(date +%m-%d_%H:%M)" >> e18.progress
for p in $(pgrep -f "scratchpad/e17_d8.sh") $(pgrep -f "fit_variants.py.*e17_d2_d8") \
         $(pgrep -f "pilot_selection.py.*e17_d2_d8") $(pgrep -f "variants_e13.py.*e17_d2_d8"); do kill $p; done
for p in $(ss -ltnp 'sport = :18012' | grep -o 'pid=[0-9]*' | cut -d= -f2 | sort -u) \
         $(pgrep -f "Meta-Llama-3.1-70B-Instruct-GPTQ-INT4"); do kill $p; done
sleep 30
nohup bash serve_judge.sh > vllm_chain4.log 2>&1 < /dev/null &
for i in $(seq 1 80); do sleep 15; curl -s -m 5 http://127.0.0.1:8011/v1/models | grep -q llama && break; done
curl -s -m 5 http://127.0.0.1:8011/v1/models | grep -q llama || { echo "chain4: judge failed to start" >> e18.progress; exit 1; }
nohup vllm-env/bin/python relay.py > relay_chain4.log 2>&1 < /dev/null &
for i in $(seq 1 20); do sleep 3; curl -s -m 5 http://127.0.0.1:18012/v1/models | grep -q llama && break; done
curl -s -m 5 http://127.0.0.1:18012/v1/models | grep -q llama || { echo "chain4: relay failed to start" >> e18.progress; exit 1; }
echo "chain4 judge up $(date +%m-%d_%H:%M)" >> e18.progress
METRICS="organization nugget_coverage reference_coverage document_importance cite_p claim_coverage coverage_relevance_rate"
for pass in 1 2; do
  for m in dsbase_rerun dspectra oracle qlink_rel usvt_cocite_rel scocite_rel cocite_rel relevance_only fixed_k \
           dspectra_modes scocite_rel_modes usvt_cocite_rel_modes; do
    missing=""
    for e in $METRICS; do test -f results/writer_s0/$m/$e/aggregated_results.csv || missing="$missing $e"; done
    [ -z "$missing" ] && continue
    EVALS="$missing" ./run_judge.sh /home/eftychia/Spectra/judge/writer/s0/$m /home/eftychia/Spectra/judge/results/writer_s0/$m \
      > logs_judge_${m}_repair$pass.log 2>&1
    echo "$m repair pass $pass [$missing ] exit $? $(date +%m-%d_%H:%M)" >> e18.progress
  done
done
for p in $(ss -ltnp 'sport = :18012' | grep -o 'pid=[0-9]*' | cut -d= -f2 | sort -u) \
         $(pgrep -f "Meta-Llama-3.1-70B-Instruct-GPTQ-INT4"); do kill $p; done
echo "CHAIN4 DONE $(date +%m-%d_%H:%M)" >> e18.progress
