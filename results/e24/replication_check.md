# E24 replication check (pool arm only)

Queries with a harness output: 62 of 63 (43 held-out, 19 design).

| criterion (held-out queries) | harness | baseline's own kept lists | difference | limit | passed |
|:--|:--|:--|:--|:--|:--|
| papers kept per query (mean) | 26.5 | 21.1 | +5.4 | ±5 | no |
| recall of human-cited references at B = kept | 0.049 | 0.045 | +0.004 | ±0.02 | yes |

Result: FAILED. By the rule the E24 analysis stops here: the expanded arm is not read until the harness matches the baseline's wrapper.

Share of queries where the harness returns the maximum of 30 papers: 0.56 (baseline: 0.27).

Means per split:

| split | n_candidates | kept_harness | kept_baseline | recall_harness_full_list | recall_harness_at_B | recall_baseline | jaccard_with_baseline | prompt_tokens | completion_tokens | seconds |
|:--|:--|:--|:--|:--|:--|:--|:--|:--|:--|:--|
| design | 101.5 | 26.0 | 22.1 | 0.043 | 0.042 | 0.036 | 0.264 | 256,726.5 | 157,629.6 | 420.9 |
| held-out | 104.5 | 26.5 | 21.1 | 0.049 | 0.049 | 0.045 | 0.253 | 302,511.4 | 40,519.3 | 269.8 |
