#!/bin/bash
# E18: the report's categories from the fitted modes instead of the writer's own
# LLM taxonomy. Same lists (dspectra, scocite_rel, usvt_cocite_rel), same writer,
# same judge. Runs after judge_chain2.sh: writer (Qwen) next to the depth-2 fits,
# then the fits are paused for the Llama judge and resumed afterwards.
#
# Rule, written before any result: paired per query, mode taxonomy vs the
# writer's taxonomy on the same list, 63 seed-0 queries, Wilcoxon; primary
# metrics organization and nugget coverage, Holm over the 3 lists x 2 metrics;
# the other judged metrics are reported without a claim.
cd /home/eftychia/Spectra/judge || exit 1
S=/tmp/claude-1019/-home-eftychia-Spectra/18196075-5232-4277-9254-16a13fe9b9fa/scratchpad
R=/home/eftychia/Spectra/d-spectra
until grep -q "JUDGE DONE" judge_chain.progress 2>/dev/null; do sleep 120; done
sleep 60
echo "E18 started $(date +%m-%d_%H:%M)" > e18.progress
nohup bash serve_qwen.sh > qwen_server.log 2>&1 < /dev/null &
until curl -s -m 5 http://127.0.0.1:18013/v1/models | grep -q qwen3; do sleep 15; done
export CUDA_VISIBLE_DEVICES="" OMP_NUM_THREADS=2 OPENAI_API_KEY=local HOSTED_VLLM_API_KEY=local \
       HOSTED_VLLM_API_BASE=http://127.0.0.1:18013/v1
for pass in 1 2; do
  for m in dspectra scocite_rel usvt_cocite_rel; do
    nice -n 19 eval-env/bin/python run_writer.py --outputs $R/outputs/dsbase_final/s0 --pools $R/pools/final_r2_s0 \
      --selections $R/selections/final/s0/$m.csv --mode_taxonomy --out writer/s0/${m}_modes > logs_writer_${m}_modes_p$pass.log 2>&1
    echo "${m}_modes pass $pass: $(ls writer/s0/${m}_modes | wc -l) reports $(date +%m-%d_%H:%M)" >> e18.progress
  done
done
for p in $(pgrep -f "api_server --model Qwen/Qwen3-8B-AWQ"); do kill $p; done
for p in $(pgrep -f "scratchpad/e17_d8.sh") $(pgrep -f "fit_variants.py.*e17_d2_d8"); do kill $p; done
sleep 20
nohup bash serve_judge.sh > vllm.log 2>&1 < /dev/null &
until curl -s -m 5 http://127.0.0.1:8011/v1/models | grep -q llama; do sleep 15; done
nohup vllm-env/bin/python relay.py > relay.log 2>&1 < /dev/null &
sleep 5
for m in dspectra_modes scocite_rel_modes usvt_cocite_rel_modes; do
  ./run_judge.sh /home/eftychia/Spectra/judge/writer/s0/$m /home/eftychia/Spectra/judge/results/writer_s0/$m > logs_judge_$m.log 2>&1
  echo "$m judged exit $? $(date +%m-%d_%H:%M)" >> e18.progress
done
for p in $(pgrep -f "judge/relay.py") $(pgrep -f "Meta-Llama-3.1-70B-Instruct-GPTQ-INT4"); do kill $p; done
sleep 20
(nohup bash $S/e17_d8.sh > $R/logs/e17_d8_chain2.log 2>&1 < /dev/null &)
echo "E18 DONE, depth-2 fits resumed $(date +%m-%d_%H:%M)" >> e18.progress
