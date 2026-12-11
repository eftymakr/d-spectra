# Judged evaluation of the selection lists: rules (2026-11-04 13:05, written before the comparison was computed)

What has been looked at so far: per-system aggregated means were produced by the judge
(one number per metric per system) but not compared across systems; the oracle's row 42 was
diagnosed (the writer linked no papers, so the judge skipped it).

## Systems (all seed 0, same writer Qwen3-8B-AWQ, same local Llama-3.1-70B judge)
DeepScholar-base's own kept list rerun through our writer (dsbase_rerun; the baseline, since
the original judged run used a different writer version), fixed-k, relevance only, D-SPECTRA
(d_ev = 8), co-citation + relevance, USVT co-citation + relevance, SPECTRA co-citation +
relevance, query link + relevance, oracle (the human-cited references). E18: the same three
lists (D-SPECTRA, SPECTRA co-citation, USVT co-citation) written with the fitted modes as
the report's taxonomy ("_modes").

## Primary endpoint and tests
- Primary metric: nugget coverage. Unit: query. Split: the 43 held-out queries (the 20
  design queries' pools were used to tune every method). All-63 means are descriptive.
- Family 1 (each method vs the DeepScholar-base rerun, nugget coverage, held-out 43, paired
  Wilcoxon): Holm over the 8 comparisons (7 methods + oracle).
- Family 2 (does any graph method beat the cheap one?): USVT co-citation + relevance (the
  frozen E11/E13 pick) vs D-SPECTRA and vs relevance only, nugget coverage, held-out 43,
  Holm over 2.
- E18 (rule already in judge/e18_chain.sh): mode taxonomy vs the writer's taxonomy on the
  same list, 63 queries, organization and nugget coverage, Holm over 3 lists x 2 metrics.
  Organization is 0.5 on every report with this judge (position bias, as in E12), so it
  cannot move; it stays in the family as pre-registered.
- Every other judged metric (reference coverage, document importance, citation precision,
  claim coverage, coverage relevance rate) is reported with uncorrected p-values and no claim.
- Missing report: the oracle's row 42 is absent from every metric; the oracle's means are
  over the 62 judged queries and its paired tests over the 42 held-out queries it has
  (or 62 overall); stated in the table.
- Cost: LLM tokens per query by the E12 model (search 43,885 for every system; filter
  199,785 for the DeepScholar-base rerun only; writer 10,502 + 1,626 per paper, papers from
  the writer's stats.json). The cost-coverage frontier is descriptive.

## Predictions, written down now
1. The DeepScholar-base rerun and fixed-k sit lowest on nugget coverage; the oracle highest.
2. The query-anchored graph methods beat the rerun on nugget coverage (recall was 3.5-4x);
   whether this survives Holm at n = 43 with a 0-1 metric that averages 0.09 is the open
   question.
3. D-SPECTRA does not beat USVT co-citation + relevance (ties on recall; the one place it
   could differ is claim coverage, E12's lead).
4. E18 (modes as taxonomy) does not change nugget coverage; organization cannot move.
