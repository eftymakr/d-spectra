# Writing and judging the selection lists

Every selection method produces a list of papers per query (`../selections/final/s<seed>/<system>.csv`).
This folder holds what turns those lists into scored reports: the writer and judge scripts, the
reports the judge read, and the judge's raw outputs.

Systems: `dsbase_rerun` (DeepScholar-base's own kept papers, rewritten by the same writer),
`fixed_k`, `relevance_only`, `dspectra`, `cocite_rel`, `usvt_cocite_rel`, `qlink_rel` and `oracle`
(the human-cited references). Search seed 0 also has `scocite_rel` and the `_modes` variants.

## Contents

| Path | Contents |
|:--|:--|
| `scripts/` | Writer (`run_writer.py`, `run_writer_all.sh`), judge (`run_judge.sh`, `relay.py`), model servers (`serve_qwen.sh`, `serve_judge.sh`, `setup_qwen.sh`) and the chain scripts of each run |
| `deepscholar-bench-local-judge.patch` | Our changes to DeepScholar-Bench's evaluation code |
| `inputs/s{0,1,2}/<system>/<query>/` | The reports the judge read: `final_report.md`, `intro.md`, `paper.csv`, `stats.json` |
| `inputs/dsbase_s0/` | DeepScholar-base's own reports, arranged for the judge (`../scripts/to_judge_format.py`) |
| `inputs_fix/s{0,1}/<system>/<query>/` | The same eight systems rewritten without the 512-token cap (search seeds 0 and 1; seed 1 has the held-out queries only) |
| `results/writer_s{0,1,2}/<system>/<metric>/` | Judge outputs on `inputs/` |
| `results/dsbase_s0/` | Judge outputs on DeepScholar-base's own reports |
| `results/writerfix_s{0,1}/<system>/<metric>/` | Judge outputs on `inputs_fix/`, held-out queries |
| `gpt_rejudge/` | A rejudge of search seed 0 with GPT-4.1, on the truncated and on the corrected reports ([gpt_rejudge/README.md](gpt_rejudge/README.md)) |

In every results folder, `<metric>/deepscholar_base.csv` has the per-query scores and
`aggregated_results.csv` the mean.

## Setup

- **Writer:** Qwen3-8B-AWQ on vLLM, with DeepScholar-base's own writing stages (introduction,
  taxonomy, insights, report), the same prompts, sampling and seed for every system.
- **Judge:** DeepScholar-Bench's evaluation code with Llama-3.1-70B-Instruct (GPTQ 4-bit) on vLLM,
  reached through a localhost relay (`scripts/relay.py`) that adapts the request format.
- **Patch:** longer timeouts for a local 70B model, a fallback when the organization judge returns
  its decision as plain text, a parser change that counts a non-arXiv link when `paper.csv` lists
  it by URL, and OpenAlex lookups that use an API key and retry on rate limits.

Both servers bind to localhost only. The scripts are kept as run and contain the paths of the
machine they ran on; set the paths at the top of each script before reusing it.

## Running

```bash
# writer: one system, one search seed
bash scripts/serve_qwen.sh &
python scripts/run_writer.py --outputs ../outputs/dsbase_final/s0 --pools ../pools/final_r2_s0 \
    --selections ../selections/final/s0/dspectra.csv --out writer/s0/dspectra
# omit --selections to rewrite DeepScholar-base's own kept papers (dsbase_rerun)

# judge: all metrics, or a subset with EVALS; optional query ids at the end
bash scripts/serve_judge.sh & python scripts/relay.py &
EVALS="nugget_coverage reference_coverage" bash scripts/run_judge.sh writer/s0/dspectra results/writer_s0/dspectra 20 21 22
```

Summaries and tests: `../scripts/judged_eval.py` (seed 0), `../scripts/judged_seeds.py` (seeds 0–2),
`../scripts/judged_fix_eval.py` (corrected reports, seed 0) and `../scripts/judged_fix_seeds.py`
(corrected reports, seeds 0 and 1), which write `../results/judged/`,
`../results/judged_s12/`, `../results/judged_fix/` and `../results/judged_fix_s1/`.

## Status of the judged results

- **Truncated reports.** The reports in `inputs/s{0,1,2}/` and their scores in
  `results/writer_s{0,1,2}/` were cut at 512 generated tokens per writer call
  (see the correction note at the top of [the results document](../docs/D-SPECTRA_results_full.md)). They are kept as run.
- **Corrected reports.** `inputs_fix/s{0,1}/` and `results/writerfix_s{0,1}/` are search seeds 0 and 1 on the 43
  held-out queries (rows 20–62), with five metrics: nugget coverage, reference coverage, citation
  precision, claim coverage and coverage relevance. `results/writerfix_s0/judge_fix.progress` is
  the run log for seed 0 and `results/writerfix_s1/seed1_fix.progress` for seed 1. Seed 2 has not
  been rerun with the corrected writer. Tests over both seeds: `../results/judged_fix_s1/summary.md`.
- **Organization** is 0.5 on every report with this judge and was not rerun.
- **Document importance** is not available for the corrected reports. The metric looks every cited
  title up on OpenAlex, and a free key allows about 1,000 lookups a day. Only the oracle's run
  finished with no failed lookup (`results/writerfix_s0/oracle/document_importance/`, mean 0.74).
  Runs with failed lookups are discarded by `../rules/docimp_rules.md` and are not in the repository.

## The LLM-filter replication (E24)

`scripts/run_filter.py` runs DeepScholar-base's own filter stage over a query's search pool or over
all papers of its expanded citation graph (`e24_chain.sh`, `e24_retry.sh`; rules in
`../rules/e24_llm_filter_rules.md`). Outputs, one folder per query with `kept.csv` and `stats.json`:
`../outputs/filter_pool/s0/` (62 of 63 queries) and `../outputs/filter_expanded/s0/` (47 queries,
39 of the 43 held-out).

The replication check on the pool arm failed one of its two criteria
(`../results/e24/replication_check.md`, `../scripts/e24_replication_check.py`): this harness keeps
26.5 papers per held-out query against 21.1 for DeepScholar-base's own lists (limit ±5); recall
0.049 against 0.045 passed. By the rule, the analysis stops there. The expanded arm has not been
analysed and its files are not a result.
