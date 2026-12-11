# Document importance for the seed-0 lists. Rules (2026-11-24, before the run)

The benchmark's document importance = min(1, median OpenAlex citation count of the documents a
report cites / median citation count of the query's important human-cited references that have
an arXiv link). It needs no judge model. Our Nov 2-6 runs returned 0 for 7 of 9 systems because
OpenAlex rate-limited the lookups (HTTP 429), so the metric was dropped. A two-query test on
11-24 returned valid values with no 429.

- Run: EVALS=document_importance judge/run_judge.sh on judge/writer/s0/<system> (the Qwen-written
  reports already judged), systems dsbase_rerun, fixed_k, relevance_only, dspectra, cocite_rel,
  usvt_cocite_rel, qlink_rel, oracle; all 63 queries; outputs judge/results/docimp_s0/<system>.
  A run with any 429 in its log is discarded and rerun, not patched.
- Statistic: per query score; the 43 held-out queries for the tests. Each system against
  dsbase_rerun, paired Wilcoxon, Holm over 7.
- Predictions: (1) every list drawn from the expanded graph (relevance_only, dspectra, cocite_rel,
  usvt_cocite_rel, qlink_rel) scores above dsbase_rerun, the co-citation and query-link lists by
  the most, because they favour well-cited papers; (2) fixed_k is within 0.05 of dsbase_rerun
  (both come from the same arXiv pool); (3) the metric is capped at 1 and counts are from today's
  OpenAlex, so it rewards popularity as such: a gain here supports "the pipeline retrieves more
  important documents", not the spectral term, and USVT co-citation is expected to gain as much
  as any SPECTRA-based list.
- The cited documents are those the 8B writer chose to cite, not the whole selection list, as
  for every other judged metric.

## Amendment (2026-11-24, same evening, before any valid result)
- The first full run was discarded as the rule requires: 55-589 log lines with HTTP 429 per system
  (the evaluator pauses 0.05 s between lookups, OpenAlex allows 10 per second). The lookup in our
  local patch of eval/utils.py now retries a 429 with exponential backoff; scores are unchanged.
- The reports of writer/s0 turned out to be truncated (results document, section 4, bug 5), so the
  metric is run on the corrected reports instead (judge/inputs_fix/s0), held-out rows 20-62, inside
  judge_fix_chain.sh. A run is valid if it logs no failed lookup ("Error fetching citation count").

## Amendment 3 (2026-12-10, before any new valid result)
- State: only the oracle's run of 11-26 finished with no failed lookup (mean 0.74 on the held-out
  queries). The runs for dsbase_rerun (335 failed lookups) and dspectra (471) are discarded as the
  rule requires. The cause is not the request rate but the free key's daily budget: one title
  search costs 0.001 USD of 1 USD a day, so about 1,000 lookups a day, and the eight systems need
  more than 3,000 distinct titles.
- Method: the evaluator's own lookup (eval/utils.py, get_citation_count_from_title: same request,
  same top-result and title-similarity rule) now stores every answered lookup in an on-disk cache
  (judge/openalex_cache.jsonl) and reuses it. A failed lookup is never stored. A prefetch script
  (judge/docimp_prefetch.py) asks for the titles the eight runs need, in the order ground-truth
  references, dsbase_rerun, then the other systems, stops at the first failed lookup and resumes
  after the daily reset. The titles are listed by running the evaluator once with the lookup
  replaced by a logger, so they are exactly the strings the evaluator asks for.
- When every title is in the cache, document importance is run for the eight systems from the
  cache only (no network), on the corrected reports (judge/writer_fix/s0), held-out rows 20-62,
  outputs judge/results/docimp_fix_s0/<system>. All eight are run from the same cache, so every
  system is normalised by the same ground-truth counts; the oracle is rerun this way too and its
  11-26 value is kept only as a check (expected within 0.05 of 0.74, counts drift over two weeks).
  A run is valid if it logs no failed lookup. Nothing is read before all eight are valid.
- Citation counts are those of the fetch dates (several days in December 2026), recorded per title.
- Statistic, family and predictions: unchanged from the rules above (each system against
  dsbase_rerun on the 43 held-out queries, paired Wilcoxon, Holm over 7; predictions 1-3).
- Seed 0 only. Document importance is not run on the seed-1 reports (rules/seed1_fix_rules.md).
