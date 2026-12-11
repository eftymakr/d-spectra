# Sparsification frontier: when does capacity control matter? Rules (2026-11-04 23:10, before any run)

Question. E19/E20 found the held-out capacity frontier flat on the 63 graphs: every d_ev from
4 to 45 predicts held-out citations equally well, which is why no eta rule or d_ev target ever
changed a selection. The flat frontier may be a property of these graphs (about 2,500
citations each) rather than of the model. This check removes citations at random and refits
the eta grid, to find the regime in which SPECTRA's capacity control would have mattered and
to place DeepScholar-Bench's graphs relative to it.

## Fits
- The 63 depth-1 graphs (data/graphs_small, search seed 0), all nodes kept, a random fraction
  keep in {0.5, 0.25, 0.1} of the citations kept (numpy default_rng(0) per graph, the same
  generator seed at every level). keep = 1.0 is E8's cv fit (results/e8_small).
- fit_variants.py --fits cv --edge_keep <keep>: the 7-eta grid {-0.1 ... 0.06} of the cv fit,
  rank 32, 6,000 epochs, beta_max 5, fit seed 0, the 10% held-out split (plus as many
  non-citations) drawn from the remaining citations with split seed 0. Outputs
  results/sparse_k{50,25,10}/operators.

## Statistics (per graph, from the cv fit's held-out points)
- gain(keep) = best held-out AUC on the eta grid - held-out AUC at eta = 0: what capacity
  control could buy at that density.
- low(keep) = held-out AUC at the most negative eta (d_ev about 4) - AUC at eta = 0: does
  less capacity help outright.
- d_ev at eta = 0 and at the best eta.

## Tests
- Primary: gain(keep) vs gain(1.0), paired Wilcoxon over the 63 graphs, Holm over the three
  keep levels. Secondary: low(keep) vs low(1.0), the same way.
- Descriptive: the mean frontier per keep level (one figure, four curves), the mean AUC at
  eta = 0 per level (the model's absolute quality as citations are removed).

## Predictions
1. gain grows monotonically as keep falls, and is significant at keep = 0.1 (Holm p < 0.05);
   at keep = 1.0 it is about 0.002 (E19).
2. The best eta moves negative as keep falls (the best d_ev drops below the eta = 0 value by
   more at every lower level).
3. At keep = 0.1, low(keep) > 0: the smallest model beats eta = 0 outright.
4. If 1-3 hold, DeepScholar-Bench's graphs are in the saturated regime by a factor of 4 or
   more in citations, and the report can state the density below which capacity control
   would have changed the fits. If gain stays flat at every level, the frontier's flatness is
   a property of the model class on citation graphs, not of the data size.
- No selection reruns: the question is about the frontier, not recall.
