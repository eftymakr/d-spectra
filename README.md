# D-SPECTRA

Direction-aware spectral evidence selection for deep-research agents.

A deep-research agent searches for papers, filters them, and hands the survivors to a writer LLM.
D-SPECTRA replaces the filter. For each query it builds a directed citation graph around the search
results, fits a directed version of [SPECTRA](https://arxiv.org/abs/2605.11142) to it, and selects
the papers to pass to the writer from the graph, with no LLM calls.

The code is evaluated on [DeepScholar-Bench](https://arxiv.org/abs/2508.20033) (63 queries, each a
real arXiv paper whose related-work section the system has to write) against DeepScholar-base, the
benchmark's reference pipeline.

## How it works

1. **Candidates.** Start from DeepScholar-base's frozen search pool for the query (about 100 arXiv
   papers). Add the references those papers cite most and the papers that cite them most, all
   published before the query paper. The result is a directed graph of about 480 papers.
2. **Model.** Fit `P(i cites j) = σ(a_i + b_j + β·K_ij)` with a low-rank kernel
   `K = n·UΣVᵀ / ‖UΣVᵀ‖_*`. The citing role (`U`) and the cited role (`V`) of a paper are separate,
   and the offsets `a`, `b` absorb activity and popularity. The realized capacity of the fit is
   `d_ev = exp(H(σ/Σσ))`, controlled by one scalar `η`.
3. **Selection.** Pick a fixed number of papers from the graph. The repository implements the
   proposed selector (greedy coverage of the fitted modes) and the alternatives it was compared
   with: relevance ranking, most-cited, SVD and USVT mode coverage, and scores that treat the query
   as a new citing paper (query link, co-citation, USVT co-citation).
4. **Writing and judging.** Each method's list goes through the same writer (DeepScholar-base's own
   writing stages) and the same judge (DeepScholar-Bench's evaluation code).

## Results in brief

All numbers are on the 43 held-out queries, with every method selecting as many papers as
DeepScholar-base kept for the query (about 21). Recall is the share of the references the human
authors cited that the selected list contains.

| Selection method | Recall of human-cited references | LLM tokens per query |
|:--|:--|:--|
| DeepScholar-base's LLM filter | 0.044 | 289k |
| Top-k by relevance, search pool only | 0.058 | 89k |
| Top-k by relevance, expanded graph | 0.090 | 89k |
| D-SPECTRA (mode coverage, `d_ev = 8`) | 0.115 | 89k |
| USVT mode coverage | 0.135 | 89k |
| Query link + relevance (directed SPECTRA) | 0.166 | 89k |
| USVT co-citation + relevance | 0.174 | 89k |

Recall is averaged over three search seeds. Tokens are for seed 0.

- **Following citations is most of the gain.** The search pools contain 6% of the references the
  human authors cited; the expanded graphs contain 37%.
- **Graph selection beats the LLM filter on recall at a third of the tokens.**
- **Capacity control does not help selection.** No `d_ev` target or rule for choosing `η` changes
  recall, and plain USVT denoising of the same citations does as well as the fitted model.
- **The fitted model is the best citation predictor.** Held-out link prediction AUC is 0.959,
  against 0.935 for the best structural baseline and 0.846 for USVT.
- **Judged reports.** With the same writer and judge, no selection method differs from the baseline
  on nugget coverage. The graph methods score higher on reference coverage and coverage relevance.

The full record, with every experiment, table and test, is in
[docs/D-SPECTRA_results_full.md](docs/D-SPECTRA_results_full.md).

## Repository layout

| Path | Contents |
|:--|:--|
| `dspectra/` | The model (`model.py`: directed and undirected SPECTRA, fitting, bisection on `η`), the selectors (`selection.py`) and an OpenAlex client |
| `scripts/` | Graph building, fitting, selection experiments, statistical tests and export of selection lists |
| `pools/` | Frozen candidate pools from DeepScholar-base, per query and search seed |
| `outputs/` | DeepScholar-base's own outputs (kept papers, reports, costs) and the LLM-filter replication |
| `selections/` | Each method's selected papers per query and seed, as passed to the writer |
| `judge/` | Writer and judge scripts, the reports the judge read, and its raw outputs ([judge/README.md](judge/README.md)) |
| `results/` | Per-query results and test tables of every experiment |
| `rules/` | Analysis rules written down before each experiment was run |
| `docs/` | The full results document and the sources it is generated from |

Citation graphs, embeddings and fitted operators are not in the repository. The scripts below
rebuild them under `data/` and `results/*/operators/`.

## Installation

```bash
uv venv --python 3.11 .venv
uv pip install --python .venv/bin/python -r requirements.txt
# with an older NVIDIA driver, add: --extra-index-url https://download.pytorch.org/whl/cu121
```

Graph building needs API keys in a `.env` file at the repository root, which is git-ignored:

```
S2_API_KEY=...          # Semantic Scholar, for the pool-based graphs
OPENALEX_API_KEY=...    # OpenAlex, for the keyword-search graphs and the judge's citation counts
```

Fitting uses a GPU. One fit of a 480-paper graph takes about 18 seconds.

## Usage

Check the model on planted directed graphs, with no data or keys needed:

```bash
.venv/bin/python scripts/synthetic_check.py --epochs 6000 --out results/synthetic_6000
```

Run the pipeline on the frozen pools of one search seed:

```bash
P=pools/final_r2_s0                  # frozen candidate pools
K=outputs/dsbase_final/s0            # DeepScholar-base's kept papers, for the matched budget
D=<DeepScholar-Bench dataset folder> # papers.csv, citations.csv, important_citations.csv

# 1. citation graphs and text embeddings
.venv/bin/python scripts/build_pool_expanded.py --pools $P --dataset_dir $D --out data/graphs_small
.venv/bin/python scripts/pilot_selection.py --graphs data/graphs_small --emb_dir data/embeddings_small --embed

# 2. fits: d_ev = 8, eta = 0, and eta chosen by held-out link prediction
.venv/bin/python scripts/fit_variants.py --pools $P --graphs data/graphs_small --worker 0/1 --out results/e8_small

# 3. selection and recall for every method
.venv/bin/python scripts/pilot_selection.py --graphs data/graphs_small --emb_dir data/embeddings_small \
    --operators results/e8_small/operators --kept_dir $K --evaluate --variants --aggregate --out results/e8_small

# 4. selection lists for the writer
.venv/bin/python scripts/export_final.py --pools $P --graphs data/graphs_small --emb_dir data/embeddings_small \
    --operators results/e8_small/operators --kept_dir $K --dataset_dir $D --out selections/final/s0
```

`--worker k/N` splits the queries over N parallel fitting jobs. Every script documents its options
in its docstring and with `--help`.

Writing and judging the lists is described in [judge/README.md](judge/README.md).

## Reproducing the experiments

Each experiment in the results document names its script and its output folder (section 5 of the
document). The main ones:

| Experiment | Script | Output |
|:--|:--|:--|
| Synthetic check | `scripts/synthetic_check.py` | `results/synthetic_6000/` |
| Main comparison and method variants | `scripts/fit_variants.py`, `scripts/pilot_selection.py` | `results/e8_small/` |
| Query-anchored scores | `scripts/variants_e11.py`, `scripts/variants_e13.py`, `scripts/variants_e15.py` | `results/e11*/`, `results/e13_*/`, `results/e15_*/` |
| Seed-averaged, Holm-corrected tests | `scripts/seed_tests.py` | `results/seed_tests/` |
| Link prediction and the capacity frontier | `scripts/linkpred_e19.py`, `scripts/frontier_e19.py` | `results/e19_linkpred/` |
| Sparsified graphs | `scripts/sparse_frontier.py`, `scripts/sparse_select_e23.py` | `results/sparse/`, `results/e23/` |
| Judged evaluation | `scripts/judged_eval.py`, `scripts/judged_seeds.py`, `scripts/judged_fix_eval.py` | `results/judged*/` |

The shell scripts that chain these runs are kept as they were run and contain paths of the machine
they ran on. Adjust the paths before reusing them.

## Data and models

- **Benchmark:** DeepScholar-Bench, [arXiv 2508.20033](https://arxiv.org/abs/2508.20033).
- **Citations:** Semantic Scholar for the pool-based graphs, OpenAlex for the keyword-search pilot.
- **Embeddings:** `BAAI/bge-m3`.
- **Writer:** Qwen3-8B-AWQ served locally with vLLM.
- **Judge:** DeepScholar-Bench's evaluation code with a local Llama-3.1-70B-Instruct. Scores are
  comparable between the systems in this repository, not with the scores in the benchmark paper,
  which uses GPT-4.1 and GPT-4o. A GPT-4.1 rejudge of one seed is in `judge/gpt_rejudge/`.

## Known issues

- The reports written on Nov 2–6, 2026 (`judge/inputs/`) were cut at 512 generated tokens per model
  call. The corrected reports for search seeds 0 and 1 are in `judge/inputs_fix/`. See the correction note at the
  top of the [results document](docs/D-SPECTRA_results_full.md).
- Two of the benchmark's seven metrics are not usable with the local judge: organization, which
  scores 0.5 on every report, and document importance, which is limited by the OpenAlex lookup
  budget.
