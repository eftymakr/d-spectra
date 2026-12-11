#!/bin/bash
# Judge the nine writer outputs of seed 0 one system at a time (three at once
# overloaded the 70B and timed out), then stop the judge and resume the depth-2 fits.
cd /home/eftychia/Spectra/judge || exit 1
S=/tmp/claude-1019/-home-eftychia-Spectra/18196075-5232-4277-9254-16a13fe9b9fa/scratchpad
echo "sequential judge started $(date +%m-%d_%H:%M)" > judge_chain.progress
for m in dsbase_rerun dspectra oracle qlink_rel usvt_cocite_rel scocite_rel cocite_rel relevance_only fixed_k; do
  ./run_judge.sh /home/eftychia/Spectra/judge/writer/s0/$m /home/eftychia/Spectra/judge/results/writer_s0/$m > logs_judge_$m.log 2>&1
  echo "$m judged exit $? $(date +%m-%d_%H:%M)" >> judge_chain.progress
done
for p in $(pgrep -f "judge/relay.py") $(pgrep -f "Meta-Llama-3.1-70B-Instruct-GPTQ-INT4"); do kill $p; done
sleep 20
echo "JUDGE DONE $(date +%m-%d_%H:%M)" >> judge_chain.progress
(nohup bash $S/e17_d8.sh > /home/eftychia/Spectra/d-spectra/logs/e17_d8_chain.log 2>&1 < /dev/null &)
echo "depth-2 d8 fits resumed $(date +%m-%d_%H:%M)" >> judge_chain.progress
