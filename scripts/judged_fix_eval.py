"""
Judged evaluation of the corrected seed-0 reports (bug 5: the Nov 2-6 writer runs were cut at 512
tokens per call). Same tests as scripts/judged_eval.py (rules: scratchpad/judged_rules.md), on the
43 held-out queries, for the eight systems that were rerun:
  family 1  each system vs the DeepScholar-base rerun on nugget coverage, paired Wilcoxon, Holm
  family 2  USVT co-citation + relevance vs D-SPECTRA and vs relevance only, Holm over 2
  other metrics: difference and uncorrected p, no claim
plus the same reports before the fix (judge/results/writer_s0) for comparison.

  python scripts/judged_fix_eval.py --tables_out new_tables_judged_fix.md
writes results/judged_fix/{rows.csv,tests.csv} and the markdown tables. Metrics that a system does
not have yet are left blank and listed.
"""
from __future__ import annotations

import argparse
import json
import os
import sys

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from seed_tests import holm  # noqa: E402

J = "/home/eftychia/Spectra/judge"
METRICS = ["nugget_coverage", "reference_coverage", "cite_p", "claim_coverage", "coverage_relevance_rate"]
ML = {"nugget_coverage": "nugget coverage", "reference_coverage": "reference coverage", "cite_p": "citation precision",
      "claim_coverage": "claim coverage", "coverage_relevance_rate": "coverage relevance (0-2)"}
SYSTEMS = ["dsbase_rerun", "fixed_k", "relevance_only", "dspectra", "cocite_rel", "usvt_cocite_rel", "qlink_rel", "oracle"]
LABEL = {"dsbase_rerun": "DeepScholar-base's own picks (rerun)", "fixed_k": "fixed-k", "relevance_only": "relevance only",
         "dspectra": "D-SPECTRA (d_ev = 8)", "cocite_rel": "co-citation + relevance", "usvt_cocite_rel": "USVT co-citation + relevance",
         "qlink_rel": "query link + relevance", "oracle": "oracle (human-cited refs)"}
SEARCH, FILTER, WRITER0, PER_PAPER = 43_885, 199_785, 10_502, 1_626


def pv(p):
    return "<0.001" if p < 0.001 else f"{p:.3f}"


def load(judge_dir, writer_dir, version):
    out, absent = [], []
    for s in SYSTEMS:
        scores = None
        for m in METRICS:
            f = f"{judge_dir}/{s}/{m}/deepscholar_base.csv"
            if not os.path.isfile(f):
                absent.append((s, m))
                continue
            d = pd.read_csv(f)[["folder_path", m]]
            d["row"] = d.folder_path.map(lambda p: int(os.path.basename(os.path.normpath(p))))
            d = d[(d.row >= 20) & (d.row <= 62)][["row", m]]
            scores = d if scores is None else scores.merge(d, on="row", how="outer")
        for _, r in scores.iterrows():
            row = int(r.row)
            st = json.load(open(f"{writer_dir}/{s}/{row}/stats.json"))
            words = len(open(f"{writer_dir}/{s}/{row}/intro.md").read().split())
            n = st["n_papers"]
            out.append({"version": version, "system": s, "row": row, "arxiv_id": st["query"].split("_", 1)[1][:10], "n_papers": n,
                        "words": words, "tokens": SEARCH + (FILTER if s == "dsbase_rerun" else 0) + WRITER0 + PER_PAPER * n,
                        **{m: r.get(m, np.nan) for m in METRICS}})
    return pd.DataFrame(out), absent


def paired(df, a, b, metric):
    x = df[df.system == a].set_index("arxiv_id")[metric].dropna()
    y = df[df.system == b].set_index("arxiv_id")[metric].dropna()
    idx = x.index.intersection(y.index)
    if len(idx) == 0:
        return None
    x, y = x[idx], y[idx]
    d = x - y
    p = wilcoxon(x, y, zero_method="wilcox").pvalue if (d != 0).any() else 1.0
    return {"n": len(idx), "mean_a": x.mean(), "mean_b": y.mean(), "diff": d.mean(), "wins": int((d > 0).sum()), "losses": int((d < 0).sum()), "p": p}


def table(title, header, lines, note=None):
    out = [f"\n#### {title}\n", "| " + " | ".join(header) + " |", "|" + "|".join([":--"] * len(header)) + "|"] + ["| " + " | ".join(x) + " |" for x in lines]
    if note:
        out += ["", note]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="results/judged_fix")
    ap.add_argument("--tables_out", required=True)
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    new, absent = load(f"{J}/results/writerfix_s0", f"{J}/writer_fix/s0", "corrected")
    old, _ = load(f"{J}/results/writer_s0", f"{J}/writer/s0", "truncated")
    pd.concat([new, old]).to_csv(f"{args.out}/rows.csv", index=False)
    T, tests = [], []
    pending = "; ".join(f"{LABEL[s]}: {ML[m]}" for s, m in absent)

    # 1. corrected means
    lines = []
    for s in SYSTEMS:
        r = new[new.system == s]
        cells = [LABEL[s], str(len(r)), f"{r.n_papers.mean():.1f}", f"{r.tokens.mean() / 1000:.0f}k", f"{r.words.mean():.0f}"]
        for m in METRICS:
            v = r[m].mean()
            cells.append("" if np.isnan(v) else (f"{v:.2f}" if m == "coverage_relevance_rate" else f"{v:.3f}"))
        lines.append(cells)
    note = ("Search seed 0, held-out queries (rows 20-62), the same Qwen3-8B writer with the 512-token cap removed and the same local Llama-3.1-70B judge. "
            "Words = length of the judged introduction. The oracle has 42 reports (query 42: the writer linked no papers). Organization is not rerun "
            "(0.5 on every report with this judge) and document importance is not available (OpenAlex's daily lookup budget)."
            + (f" Not yet judged, left blank: {pending}." if pending else ""))
    T += table("Judged fix: scores on the corrected reports, held-out 43 queries (seed 0)",
               ["", "n judged", "papers", "tokens / query", "words"] + [ML[m] for m in METRICS], lines, note)

    # 2. truncated vs corrected, same system
    lines = []
    for s in SYSTEMS:
        cells = [LABEL[s]]
        a, b = new[new.system == s].set_index("arxiv_id"), old[old.system == s].set_index("arxiv_id")
        idx = a.index.intersection(b.index)
        cells.append(f"{b.loc[idx, 'words'].mean():.0f} → {a.loc[idx, 'words'].mean():.0f}")
        for m in ("nugget_coverage", "reference_coverage", "claim_coverage"):
            x, y = a.loc[idx, m], b.loc[idx, m]
            if x.isna().all():
                cells.append("")
                continue
            d = x - y
            p = wilcoxon(x, y).pvalue if (d != 0).any() else 1.0
            cells.append(f"{y.mean():.3f} → {x.mean():.3f} ({int((d > 0).sum())}/{int((d < 0).sum())}, p={pv(p)})")
            tests.append({"family": "fix_vs_truncated", "a": s + " corrected", "b": s + " truncated", "metric": m, "n": len(idx), "mean_a": x.mean(),
                          "mean_b": y.mean(), "diff": d.mean(), "wins": int((d > 0).sum()), "losses": int((d < 0).sum()), "p": p, "holm": np.nan})
        lines.append(cells)
    T += table("Judged fix: the same lists before and after the fix (held-out, truncated → corrected; wins/losses over queries, uncorrected p)",
               ["", "words in the introduction", "nugget coverage", "reference coverage", "claim coverage"], lines,
               "Descriptive: the writer samples differently once the cap is gone, so this is not a controlled comparison of length alone.")

    # 3. family 1 and 2 on nugget coverage, corrected reports; the truncated run's result next to it
    for name, df in (("corrected", new), ("truncated", old)):
        fam = [(s, paired(df, s, "dsbase_rerun", "nugget_coverage")) for s in SYSTEMS if s != "dsbase_rerun"]
        hp = holm([r["p"] for _, r in fam])
        for (s, r), h in zip(fam, hp):
            tests.append({"family": f"1_{name}", "a": s, "b": "dsbase_rerun", "metric": "nugget_coverage", **r, "holm": h})
        fam2 = [(s, paired(df, "usvt_cocite_rel", s, "nugget_coverage")) for s in ("dspectra", "relevance_only")]
        hp2 = holm([r["p"] for _, r in fam2])
        for (s, r), h in zip(fam2, hp2):
            tests.append({"family": f"2_{name}", "a": "usvt_cocite_rel", "b": s, "metric": "nugget_coverage", **r, "holm": h})
    t = pd.DataFrame(tests)
    f1n, f1o = t[t.family == "1_corrected"].set_index("a"), t[t.family == "1_truncated"].set_index("a")
    lines = [[LABEL[s], str(int(r.n)), f"{r.mean_a:.3f}", f"{r.mean_b:.3f}", f"{r['diff']:+.3f}", f"{int(r.wins)} / {int(r.losses)}", pv(r.p), pv(r.holm),
              f"{f1o.loc[s, 'diff']:+.3f} (Holm {pv(f1o.loc[s, 'holm'])})"] for s, r in f1n.iterrows()]
    T += table("Judged fix: each method vs DeepScholar-base's own picks on nugget coverage, corrected reports (held-out 43, paired Wilcoxon, Holm over 7)",
               ["", "n", "method", "DS-base rerun", "diff", "wins / losses", "p", "Holm p (7)", "truncated reports: diff (Holm over 7)"], lines,
               "The last column is the same test on the truncated reports of Nov 2-6, restricted to the same seven systems (3.20 corrected over eight).")
    f2 = t[t.family == "2_corrected"]
    lines = [[LABEL[r.b], str(int(r.n)), f"{r.mean_a:.3f}", f"{r.mean_b:.3f}", f"{r['diff']:+.3f}", f"{int(r.wins)} / {int(r.losses)}", pv(r.p), pv(r.holm)]
             for _, r in f2.iterrows()]
    T += table("Judged fix: USVT co-citation + relevance vs D-SPECTRA and vs relevance only on nugget coverage, corrected reports (held-out 43, Holm over 2)",
               ["", "n", "USVT co-citation + relevance", "other", "diff", "wins / losses", "p", "Holm p (2)"], lines)

    # 4. other metrics vs the baseline, uncorrected
    lines = []
    for s in SYSTEMS:
        if s == "dsbase_rerun":
            continue
        cells = [LABEL[s]]
        for m in METRICS:
            r = paired(new, s, "dsbase_rerun", m)
            if r is None:
                cells.append("")
                continue
            cells.append(f"{r['diff']:+.3f} ({pv(r['p'])})")
            if m != "nugget_coverage":
                tests.append({"family": "other_corrected", "a": s, "b": "dsbase_rerun", "metric": m, **r, "holm": np.nan})
        lines.append(cells)
    T += table("Judged fix: every metric vs DeepScholar-base's own picks, corrected reports (held-out 43; difference and uncorrected p, no claim)",
               [""] + [ML[m] for m in METRICS], lines)
    pd.DataFrame(tests).to_csv(f"{args.out}/tests.csv", index=False)
    open(args.tables_out, "w").write("\n".join(T) + "\n")
    print("\n".join(T))
    if absent:
        print("\nPENDING:", pending)


if __name__ == "__main__":
    main()
