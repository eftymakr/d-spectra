# E19 and E20: rules, written before results (2026-11-03 evening)

Motivation (from re-reading SPECTRA against our fits): (i) SPECTRA's own evaluation is
link prediction at matched parameters, which we never reported for the directed fit;
(ii) our held-out AUC is flat in eta over [-0.1, 0] (0.958 everywhere), i.e. a flat
capacity frontier, which explains why d_ev targeting never changed selections;
(iii) our eta = 0 fits reach d_ev 24-31 under the rank cap 32 (median 28, 76% above
0.85 x cap), SPECTRA's "rank-cap-binding" regime, where its advice is to raise r.

## E19a: link prediction table (no GPU)
- Graphs: all 63 depth-1 graphs (data/graphs_small); no design/held-out split, since
  nothing is tuned (eta = 0 is SPECTRA's default; baselines have no knobs).
- Split: the cv fits' own split, heldout_split(A, frac = 0.1, seed = 0): 10% of
  citations held out plus as many uniformly drawn non-citations. Baselines score on
  A_train = A with the held-out citations removed, the same information the fit saw.
- Methods: directed SPECTRA fit at eta = 0 (AUC/AP read from the cv fit's recorded
  held-out points, fitted without the held-out pairs); truncated SVD at rank 32 of
  A_train (the rank-cap-only baseline); USVT of A_train; preferential attachment
  out-degree(i) x in-degree(j); in-degree(j) alone (popularity); bibliographic-coupling
  path count (A A^T A)_ij.
- Primary: AUC-ROC, mean over 63 graphs; paired Wilcoxon fit vs each baseline, Holm
  over the 5 baselines. Secondary: average precision, same tests. Also reported: the
  fit's AUC range over the eta grid (descriptive, no test).
- Output: results/e19_linkpred/per_graph.csv, tests.csv.

## E19b: per-query capacity frontier figure (no GPU, descriptive)
- From the cv fits' recorded (eta, d_ev, AUC) at eta in {-0.1, -0.06, -0.03, 0, 0.02,
  0.04, 0.06}, rank cap 32: one thin line per query (63), the mean curve bold, AUC vs
  d_ev. No test; it illustrates the flat frontier inside the reachable range.

## E20: held-out AUC at rank caps 64 and 128 (GPU, after chain4)
Correction (same evening): E9 already fitted caps 8, 64 and 128 after the QR fix
(d_ev at eta = 0: 7.8, 28.0, 43.3, 44.7 at caps 8, 32, 64, 128; recall unchanged),
and already tested prefixes and best-of-3 restarts (nothing). What E9 lacks is SPECTRA's
own criterion for the regime: whether held-out link prediction improves with the cap.
- Fits: fit_variants.py --rank 64 / 128, fits cv only (same 7-eta grid, same split
  seed 0, same epochs/lr/beta_max 5), all 63 graphs, into results/e20_r64, e20_r128.
- Primary: held-out AUC at eta = 0, r = 64 and r = 128 vs r = 32 (results/e8_small),
  paired Wilcoxon over 63 graphs, Holm over the 2 caps.
- Secondary: the frontier figure redrawn with three caps (SPECTRA's Figure 2); the
  regime is "binding" if the best AUC keeps improving with r, "saturated" if the best
  AUC sits at similar d_ev across caps.
- No selection reruns: E9 already showed recall unchanged at caps 64 and 128.
