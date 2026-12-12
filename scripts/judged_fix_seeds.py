"""
Judged evaluation of the corrected reports on search seeds 0 and 1 (rules/seed1_fix_rules.md).
Two readings on the 43 held-out queries, eight systems:
  (a) seed 1 alone
  (b) seeds 0 and 1 averaged per query (a query missing in one seed keeps the seed it has)
For each reading:
  family 1  each system vs the DeepScholar-base rerun on nugget coverage, paired Wilcoxon, Holm over 7
  family 2  USVT co-citation + relevance vs D-SPECTRA and vs relevance only, Holm over 2
  other metrics: difference from the rerun and uncorrected p, no claim

  python scripts/judged_fix_seeds.py
writes results/judged_fix_s1/{rows.csv,avg.csv,tests.csv,summary.md}.
"""
from __future__ import annotations

import os
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from judged_fix_eval import J, LABEL, METRICS, ML, SYSTEMS, load, paired, pv  # noqa: E402
from seed_tests import holm  # noqa: E402

OUT = "results/judged_fix_s1"
BASE = "dsbase_rerun"


def md(title, header, lines, note=None):
    out = [f"\n#### {title}\n", "| " + " | ".join(header) + " |", "|" + "|".join([":--"] * len(header)) + "|"]
    out += ["| " + " | ".join(x) + " |" for x in lines]
    return out + (["", note] if note else [])


def reading(df, name, tests):
    """Tables and test rows for one reading; df has one row per (system, query)."""
    T = []
    lines = []
    for s in SYSTEMS:
        d = df[df.system == s]
        lines.append([LABEL[s], str(d.nugget_coverage.notna().sum())] + [f"{d[m].mean():.3f}" if m != "coverage_relevance_rate" else f"{d[m].mean():.2f}" for m in METRICS])
    T += md(f"Judged fix seeds: {name}, mean scores on the held-out queries", ["", "n"] + [ML[m] for m in METRICS], lines)

    fam1 = [(s, paired(df, s, BASE, "nugget_coverage")) for s in SYSTEMS if s != BASE]
    hp = holm([r["p"] for _, r in fam1])
    lines = []
    for (s, r), h in zip(fam1, hp):
        lines.append([LABEL[s], str(r["n"]), f"{r['mean_a']:.3f}", f"{r['mean_b']:.3f}", f"{r['diff']:+.3f}", f"{r['wins']} / {r['losses']}", pv(r["p"]), pv(h)])
        tests.append({"reading": name, "family": 1, "a": s, "b": BASE, "metric": "nugget_coverage", **r, "holm": h})
    T += md(f"Judged fix seeds: {name}, each method vs the DeepScholar-base rerun on nugget coverage (paired Wilcoxon, Holm over 7)",
            ["", "n", "method", "rerun", "diff", "wins / losses", "p", "Holm p (7)"], lines)

    fam2 = [(o, paired(df, "usvt_cocite_rel", o, "nugget_coverage")) for o in ("dspectra", "relevance_only")]
    hp = holm([r["p"] for _, r in fam2])
    lines = []
    for (o, r), h in zip(fam2, hp):
        lines.append([LABEL[o], str(r["n"]), f"{r['mean_a']:.3f}", f"{r['mean_b']:.3f}", f"{r['diff']:+.3f}", f"{r['wins']} / {r['losses']}", pv(r["p"]), pv(h)])
        tests.append({"reading": name, "family": 2, "a": "usvt_cocite_rel", "b": o, "metric": "nugget_coverage", **r, "holm": h})
    T += md(f"Judged fix seeds: {name}, USVT co-citation + relevance vs D-SPECTRA and vs relevance only on nugget coverage (Holm over 2)",
            ["", "n", "USVT co-citation + relevance", "other", "diff", "wins / losses", "p", "Holm p (2)"], lines)

    lines = []
    for s in SYSTEMS:
        if s == BASE:
            continue
        cells = []
        for m in METRICS:
            r = paired(df, s, BASE, m)
            cells.append(f"{r['diff']:+.3f} ({pv(r['p'])})")
            if m != "nugget_coverage":
                tests.append({"reading": name, "family": 0, "a": s, "b": BASE, "metric": m, **r, "holm": float("nan")})
        lines.append([LABEL[s]] + cells)
    T += md(f"Judged fix seeds: {name}, every metric vs the DeepScholar-base rerun (difference and uncorrected p, no claim)", [""] + [ML[m] for m in METRICS], lines)
    return T


def main():
    os.makedirs(OUT, exist_ok=True)
    frames = []
    for seed in (0, 1):
        d, absent = load(f"{J}/results/writerfix_s{seed}", f"{J}/writer_fix/s{seed}", "corrected")
        assert not absent, absent
        d["seed"] = seed
        frames.append(d)
    rows = pd.concat(frames, ignore_index=True)
    rows.to_csv(f"{OUT}/rows.csv", index=False)

    s1 = rows[rows.seed == 1].copy()
    avg = rows.groupby(["system", "row"], as_index=False)[METRICS].mean()
    avg["n_seeds"] = rows.groupby(["system", "row"]).size().values
    avg["arxiv_id"] = avg.row.astype(str)   # the benchmark row identifies the query in both seeds
    s1["arxiv_id"] = s1.row.astype(str)
    avg.to_csv(f"{OUT}/avg.csv", index=False)

    tests, T = [], ["# Corrected reports, search seeds 0 and 1 (rules/seed1_fix_rules.md)"]
    T += reading(avg, "seeds 0 and 1 averaged", tests)
    T += reading(s1, "seed 1 alone", tests)

    lines = []
    for s in SYSTEMS:
        cells = []
        for m in ("nugget_coverage", "reference_coverage", "coverage_relevance_rate"):
            a = rows[(rows.system == s) & (rows.seed == 0)][m].mean()
            b = rows[(rows.system == s) & (rows.seed == 1)][m].mean()
            cells.append(f"{a:.3f} / {b:.3f}" if m != "coverage_relevance_rate" else f"{a:.2f} / {b:.2f}")
        w = [rows[(rows.system == s) & (rows.seed == k)].words.mean() for k in (0, 1)]
        lines.append([LABEL[s]] + cells + [f"{w[0]:.0f} / {w[1]:.0f}"])
    T += md("Judged fix seeds: per-seed means (seed 0 / seed 1)", ["", "nugget coverage", "reference coverage", "coverage relevance (0-2)", "words in the introduction"], lines)

    pd.DataFrame(tests).to_csv(f"{OUT}/tests.csv", index=False)
    open(f"{OUT}/summary.md", "w").write("\n".join(T) + "\n")
    print("\n".join(T))


if __name__ == "__main__":
    main()
