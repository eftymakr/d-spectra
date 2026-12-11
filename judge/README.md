# Judged evaluation: inputs, outputs and scripts, as run (Nov 2-6, 2026)

- `inputs/s{0,1,2}/<system>/<query>/` — the folders the DeepScholar-Bench judge read, one per
  held-out query (ids as in the frozen pools): `final_report.md`, `intro.md`, `paper.csv`,
  `stats.json`, written by the Qwen3-8B-AWQ writer (`scripts/run_writer.py`) from the selection
  list in `../selections/final/s<seed>/<system>.csv`. Systems: dspectra, cocite_rel,
  usvt_cocite_rel, qlink_rel, fixed_k, relevance_only, oracle, dsbase_rerun (DeepScholar-base's
  own papers, re-written by the same writer); seed 0 also has scocite_rel and the `_modes` variants.
  `inputs/dsbase_s0/` is DeepScholar-base's own output arranged for the judge (`scripts/to_judge_format.py`).
- `results/writer_s{0,1,2}/<system>/<metric>/` — the raw outputs of the local Llama-3.1-70B judge,
  per metric; `results/dsbase_s0/` the same for DeepScholar-base's own output.
- `deepscholar-bench-local-judge.patch` — our changes to the DeepScholar-Bench eval code (commit it
  was made against: see the `index` lines): longer timeouts for a local 70B, a string-decision
  fallback in the organization judge, and the parser change that counts a non-arXiv link when
  `paper.csv` lists it by URL (`eval/parsers/deepscholar_base.py`).
- `scripts/` — `run_judge.sh` (judge via a localhost relay, `relay.py`), `serve_judge.sh` /
  `serve_qwen.sh` / `setup_qwen.sh` (vLLM servers, localhost only), `run_writer.py` /
  `run_writer_all.sh` (writer), `judge_chain.sh` / `seeds12_chain.sh` (the runs as chained).
  Summaries: `../scripts/judged_eval.py` (seed 0) and `../scripts/judged_seeds.py` (seeds 0-2)
  -> `../results/judged`, `../results/judged_s12`.

## Corrected reports (bug 5) and what exists for them (Nov 24-29, 2026)

The reports in `inputs/s{0,1,2}/` and their scores in `results/writer_s{0,1,2}/` are truncated at
512 generated tokens per writer call (`BUG5_writer_truncation.md`). They are kept as run.

- `inputs_fix/s0/<system>/<query>/` — the same eight systems rewritten without the cap, search
  seed 0 only. **Seeds 1 and 2 have not been rerun with the corrected writer.**
- `results/writerfix_s0/<system>/<metric>/` — the local Llama-3.1-70B judge on those reports,
  held-out queries (rows 20-62): nugget_coverage, reference_coverage, cite_p, claim_coverage,
  coverage_relevance_rate. `deepscholar_base.csv` has the per-query scores,
  `aggregated_results.csv` the mean. `judge_fix.progress` is the run log (two server failures and
  the reruns of claim coverage and coverage relevance for relevance_only and fixed_k).
  Per-query table and tests: `../results/judged_fix/{rows.csv,tests.csv}`
  (`../scripts/judged_fix_eval.py`; `rows.csv` also has the truncated scores, column `version`).
- **Document importance is not available.** The free OpenAlex key allows about 1,000 title lookups
  a day. Only the oracle's run finished with no failed lookup
  (`results/writerfix_s0/oracle/document_importance/`, mean 0.74). The runs for dsbase_rerun
  (335 failed lookups) and dspectra (471) are invalid by `../rules/docimp_rules.md` and are not
  in the repository; the other five systems were not run. Organization was not rerun (0.5 on
  every report with this judge).
- `scripts/judge_fix_chain.sh`, `judge_fix_chain2.sh`, `judge_fix_chain3.sh` — the judging as
  chained. `serve_judge.sh` now sets `--max-seq-len-to-capture 12288` (a request past 8,192
  tokens crashed vLLM 0.6.3).

## E24: DeepScholar-base's LLM filter with our harness (Nov 24-26, 2026)

Rules: `../rules/e24_llm_filter_rules.md`. Code: `scripts/run_filter.py`, `e24_chain.sh`,
`e24_retry.sh`. Outputs, one folder per query with `kept.csv` (the ranked list) and `stats.json`
(candidates, number kept, tokens, seconds): `../outputs/filter_pool/s0/` (62 of 63 queries) and
`../outputs/filter_expanded/s0/` (47 queries, 39 of the 43 held-out); run log `../outputs/e24.progress`.

The replication check on the pool arm **failed one of its two criteria**
(`../results/e24/replication_check.md`, `../scripts/e24_replication_check.py`): the harness keeps
26.5 papers per held-out query against 21.1 for DeepScholar-base's own lists (limit ±5); recall
0.049 against 0.045 passed. By the rule the analysis stops there, so the expanded arm has not been
analysed and its files should not be read as a result until the harness matches Mateo's wrapper.
