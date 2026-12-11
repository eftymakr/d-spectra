# Bug 5: the Nov 2-6 writer runs were capped at 512 generated tokens per LLM call

Found 2026-11-24 while replicating DeepScholar-base's filter stage (E24). The bug is in the writer
harness of this repository, `judge/scripts/run_writer.py`, not in the wrapper that produced
DeepScholar-base's own runs (`outputs/dsbase_final/`).

## What happened
`deepscholar_base.configs.Configs(lm=...)` derives its stage models (filter, search, taxonomize,
generation) from `lm` after removing `max_completion_tokens`, so each falls back to LOTUS's default
of 512 tokens. This is the upstream bug the baseline wrapper fixes by passing every stage model
explicitly; `run_writer.py` built `Configs(lm=lm)` and re-introduced it. Every report in
`judge/inputs/s{0,1,2}` (all systems, all three seeds) was therefore written with each call cut at
512 tokens. Evidence: 280-360 "truncated by the max_tokens limit (512)" warnings per system log;
the judged `intro.md` files end mid-sentence; held-out introductions average 385-406 words against
520-546 after the fix (and 700-850 for the GPT-4.1-mini reports in `judge/gpt_rejudge/`, which never had the cap).

## What it affects
- Every judged number that uses the Qwen-written reports: the three-seed Llama-judge table, its
  per-seed and paired-difference tables, and the "Qwen3-8B writer" columns of the GPT-4.1 rejudge.
  All systems were truncated alike, so comparisons between systems remain like for like, but the
  absolute scores are those of reports cut short by roughly a quarter to a third.
- The reading "the judge is not the limit; the 8B writer masks the gap" compares truncated Qwen
  reports with complete GPT-4.1-mini reports. Model strength and truncation are confounded there.
- Not affected: every retrieval result (recall, AUC, capacity experiments), the selection lists,
  DeepScholar-base's own reports and cost logs, the GPT-4.1-mini reports.
- Correction (11-29): an earlier version of this note guessed that the bug explains the gap in
  claim coverage between DeepScholar-base's own reports (0.33) and our rerun of the same lists (0.61). It does
  not: the corrected rerun scores 0.608 against 0.609 for the truncated one.

## Result of the corrected run (11-29; results/judged_fix, results doc section 3.25)
Seed 0, 43 held-out queries, same local Llama-70B judge. Nugget coverage: baseline rerun 0.052, the
six methods 0.048-0.071 (every Holm p = 1.0), oracle 0.144 (+0.091 over the baseline, 15 wins / 2
losses, Holm p = 0.005; on the truncated reports +0.046, Holm 0.087). Reference coverage is above
the baseline for every graph method (+0.074 to +0.103). So the tie between the methods and the
baseline holds on complete reports, and the oracle now separates: the earlier reading that this
judge cannot resolve retrieval differences is withdrawn.

## Fix and rerun
- `run_writer.py` now passes each stage model explicitly with max_tokens 10,000 and asserts it.
- Seed 0 rerun finished 2026-11-25 04:51: `judge/inputs_fix/s0/<system>/<row>/`, all 43 held-out
  queries for all eight systems, no truncation (two design queries failed: dsbase_rerun 004 on the
  context window, qlink_rel 019 on a timeout; neither is used by the tests).
- The same Llama-70B judge was run on the corrected held-out reports (`scripts/judge_fix_chain.sh`,
  `judge_fix_chain2.sh`, `judge_fix_chain3.sh`): `judge/results/writerfix_s0/`. Document importance
  is not available (OpenAlex lookup budget; see `judge/README.md`).
- Not yet done: a GPT-4.1 rejudge of `judge/inputs_fix/s0`, which would replace
  `gpt_rejudge/results/qwen_writer_s0` as the "Qwen3-8B writer" column, and the corrected writer
  on seeds 1 and 2.
