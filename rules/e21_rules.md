# E21: an inductive citing role for the query (cold start), rules written before results (2026-11-03)

Motivation: E19 shows the directed fit is far better at predicting citations than any
structural baseline (AUC 0.958 vs <= 0.934), yet as a selector it ties USVT co-citation.
Every selector so far approximates the query by averaging anchors (the most text-relevant
pool papers), because the query has no reference list and hence no fitted citing role.
E21 gives the query its own role: a ridge map from text embedding to fitted citing role,
learned on the graph's nodes, applied to the query's abstract.

## Pseudo-queries (primary)
- Graphs: the 63 depth-1 graphs (data/graphs_small). Per graph, up to 20 pseudo-queries
  drawn without replacement (numpy default_rng(0)) from pool papers (source = seed) with
  at least 5 in-graph references.
- Fit: the pseudo-query nodes are removed entirely (no edges in either direction), and the
  remaining graph is fitted once at eta = 0, rank 32, 6,000 epochs, beta_max 5, fit seed 0
  (the E8 settings). One fit per graph.
- Inductive role: ridge regression (with intercept) from the node text embeddings to the
  fitted citing factors U, trained on the fitted nodes with at least one outgoing edge;
  the ridge penalty is chosen by leave-one-out GCV over {1e-2, ..., 1e4} on the training
  nodes (sklearn RidgeCV). The pseudo-query's role u_q is the map applied to its text
  embedding; its score is the fit's own row, b_j + beta * n * (u_q * sigma) . V_j / sum(sigma)
  (the citing offset a_q shifts the whole row and is dropped).
- Methods, candidates = the fitted nodes, text relevance of the pseudo-query to them from
  the same embeddings: relevance only; USVT co-citation + relevance (5 anchors, 0.75);
  SPECTRA co-citation + relevance (5 anchors, eta = 0 fit, 0.75); query link + relevance
  (10 anchors, 0.75); inductive role alone; inductive role + relevance (0.75). Anchors
  are the most relevant pool papers with outgoing edges, as in export_final.py.
  Mixing weight, anchor counts and B are frozen from E10-E13, nothing tuned.
- Ground truth: the pseudo-query's in-graph references among the candidates. Recall at
  B = 15 (primary; the median kept budget) and B = 30.
- Test: the unit is the graph (mean recall over its pseudo-queries), 43 held-out graphs,
  paired Wilcoxon, Holm over the two primary comparisons: inductive + relevance vs USVT
  co-citation + relevance, and vs SPECTRA co-citation + relevance. Per-pseudo-query
  tests and the design graphs are reported as descriptive.

## Real queries (secondary, conditional)
- The 43 held-out benchmark queries, the E8 eta = 0 fits (results/e8_small, full graph),
  the ridge map trained on all fitted nodes with an outgoing edge, applied to the query's
  own title + abstract embedding (the "query" vector of the embeddings file). Score and
  mixing as above; B = kept; recall of human-cited references as in E8-E15; search seed 0.
- Reported in full, but by the rule it is read only if the primary shows a win: Holm over
  the same two comparisons. A win on pseudo-queries without one on real queries means
  the remaining gap is the human reference lists, not the predictor.
