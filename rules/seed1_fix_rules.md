# The corrected writer and the judge on search seed 1. Rules (2026-12-10, before the run)

Why. The judged results on complete reports (results document 3.25) are search seed 0 only; the
three-seed tables (3.20) are from reports cut at 512 tokens per call (bug 5). One more seed is
rerun to see whether 3.25's conclusions depend on the seed. Seed 1 is taken because it is the
next in order; the choice was made before any seed-1 result on complete reports exists. Seed 2
is not rerun unless asked for, whatever seed 1 shows.

## Run
- Writer: judge/run_writer.py as fixed for bug 5 (every stage model with max_tokens 10,000,
  asserted), same model (Qwen3-8B-AWQ), sampling and writer seed as every earlier run, on the
  seed-1 lists selections/final/s1/<system>.csv and DeepScholar-base's seed-1 kept lists, for the
  eight systems dsbase_rerun, fixed_k, relevance_only, dspectra, cocite_rel, usvt_cocite_rel,
  qlink_rel, oracle. Only the 43 held-out queries are written (rows 20-62; the design queries are
  not used by any test). Two passes: the second only retries queries that failed in the first.
  Outputs judge/writer_fix/s1/<system>/<row>.
- Judge: the same local Llama-3.1-70B, patch and relay as 3.25, metrics nugget_coverage,
  reference_coverage, cite_p, claim_coverage, coverage_relevance_rate; outputs
  judge/results/writerfix_s1/<system>. Organization (0.5 on every report with this judge) and
  document importance (OpenAlex budget) are not run. A metric that fails for a system is rerun
  for that system only, unchanged; no report is rewritten after it has been judged.

## Statistic
- Unit = query, the 43 held-out queries. Two readings, both reported:
  (a) seed 1 alone; (b) seeds 0 and 1 averaged per query (a query missing in one seed keeps the
  seed it has, as in the three-seed analysis).
- Family 1 (primary, on reading b): each of the seven systems against dsbase_rerun on nugget
  coverage, paired Wilcoxon, Holm over 7.
- Family 2 (on reading b): usvt_cocite_rel against dspectra and against relevance_only on nugget
  coverage, Holm over 2.
- Every other metric: difference from dsbase_rerun with an uncorrected p, no claim.
- Reading (a) repeats both families on seed 1 alone, as a replication of 3.25, with its own Holm.

## Predictions
1. The oracle separates from the baseline on nugget coverage: after Holm on reading (b), and by at
   least +0.05 on seed 1 alone.
2. No method separates from the baseline on nugget coverage in either reading; every difference
   within +/- 0.03 on reading (b).
3. Reference coverage and coverage relevance are above the baseline for every graph list
   (dspectra, cocite_rel, usvt_cocite_rel, qlink_rel) on seed 1 alone.
4. usvt_cocite_rel and dspectra do not differ on nugget coverage.

## Decision rule
- 1-3 hold: the report states 3.25's conclusions for two seeds. 
- Prediction 1 fails on seed 1 alone (oracle within +0.03 of the baseline): the oracle's
  separation is reported as seed-dependent and "the instrument resolves a retrieval difference of
  the oracle's size" is weakened to seed 0.
- A method separates from the baseline after Holm on reading (b): reported as found, with the
  seed-0 and seed-1 values side by side; no further seed is run to confirm or remove it without
  a new rule.
- No change to the writer, the judge, the lists or the tests after results are seen.
