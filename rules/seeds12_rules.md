# Judged evaluation on search seeds 1 and 2: rules (2026-11-04 23:10, before any writer run)

Purpose. The seed-0 judged evaluation (judged_rules.md, results doc 3.20) is a tie on nugget
coverage with 43 pairs. Seeds 1 and 2 have exported lists for every frozen method; running them
through the same writer and judge gives 129 pairs, enough to resolve a 0.02 gap if it is real.

## Systems and runs
- Per seed in {1, 2}: DeepScholar-base's own kept lists for that seed (outputs/dsbase_final/s<seed>)
  rerun through the writer; fixed-k; relevance only; D-SPECTRA (d_ev = 8); co-citation +
  relevance; USVT co-citation + relevance; query link + relevance; oracle. SPECTRA co-citation
  + relevance was exported for seed 0 only and is not rerun (seed 0 is its only judged seed).
- Writer: judge/run_writer.py, Qwen3-8B-AWQ, the same prompts, sampling and seed as seed 0,
  pools/final_r2_s<seed> for snippets. A second pass rewrites queries that failed the first.
- Judge: the local Llama-3.1-70B, all seven metrics, one system at a time, results in
  judge/results/writer_s<seed>/<system>/<metric>/. Reports the writer leaves without linked
  papers are not judged and are missing for that seed.

## Analysis (an extension of judged_rules.md, nothing else changes)
- Primary metric nugget coverage; unit = query; the per-query score is the mean over the seeds
  that have it (1-3); the 43 held-out queries.
- Family 1: each of the 7 seed-averaged systems vs the seed-averaged DeepScholar-base rerun,
  paired Wilcoxon, Holm over 7. Family 2: USVT co-citation + relevance vs D-SPECTRA and vs
  relevance only, Holm over 2.
- Per-seed means and the seed-0-only table stay as descriptive rows; reference coverage,
  citation precision, claim coverage and coverage relevance with uncorrected p and no claim;
  organization and document importance reported as unusable unless document importance is
  recomputed for every run first (OpenAlex quota), in which case it joins the no-claim set.
- Cost by the E12 token model, per seed.

## Predictions
1. The oracle beats the baseline on nugget coverage after Holm with 129 pairs.
2. No other method separates from the baseline on nugget coverage after Holm; every
   seed-averaged difference stays within +-0.03.
3. Reference coverage and coverage relevance keep their seed-0 direction for every graph
   method (above the baseline).
4. D-SPECTRA and USVT co-citation + relevance do not differ (family 2).
