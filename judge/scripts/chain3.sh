#!/bin/bash
# E18 writer runs (Qwen next to the depth-2 fits), then the judge on the seven
# systems that timed out plus the three E18 systems (fits paused meanwhile).
cd /home/eftychia/Spectra/judge || exit 1
S=/tmp/claude-1019/-home-eftychia-Spectra/18196075-5232-4277-9254-16a13fe9b9fa/scratchpad
R=/home/eftychia/Spectra/d-spectra
echo "chain3 started $(date +%m-%d_%H:%M)" > e18.progress
nohup bash serve_qwen.sh > qwen_server.log 2>&1 < /dev/null &
for i in $(seq 1 80); do sleep 15; curl -s -m 5 http://127.0.0.1:18013/v1/models | grep -q qwen3 && break; done
curl -s -m 5 http://127.0.0.1:18013/v1/models | grep -q qwen3 || { echo "qwen failed to start" >> e18.progress; exit 1; }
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
sleep 30
nohup bash serve_judge.sh > vllm.log 2>&1 < /dev/null &
until curl -s -m 5 http://127.0.0.1:8011/v1/models | grep -q llama; do sleep 15; done
nohup vllm-env/bin/python relay.py > relay.log 2>&1 < /dev/null &
sleep 5
echo "judge up $(date +%m-%d_%H:%M)" >> e18.progress
for m in oracle qlink_rel usvt_cocite_rel scocite_rel cocite_rel relevance_only fixed_k dspectra_modes scocite_rel_modes usvt_cocite_rel_modes; do
  rm -rf results/writer_s0/$m
  ./run_judge.sh /home/eftychia/Spectra/judge/writer/s0/$m /home/eftychia/Spectra/judge/results/writer_s0/$m > logs_judge_$m.log 2>&1
  echo "$m judged exit $? $(date +%m-%d_%H:%M)" >> e18.progress
done
for p in $(pgrep -f "judge/relay.py") $(pgrep -f "Meta-Llama-3.1-70B-Instruct-GPTQ-INT4"); do kill $p; done
sleep 30
(nohup bash $S/e17_d8.sh > $R/logs/e17_d8_chain3.log 2>&1 < /dev/null &)
echo "CHAIN3 DONE, depth-2 fits resumed $(date +%m-%d_%H:%M)" >> e18.progress
