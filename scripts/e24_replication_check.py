"""
E24 replication check (rules/e24_llm_filter_rules.md): does DeepScholar-base's filter stage, run
with our harness over the pool (outputs/filter_pool/s0), reproduce DeepScholar-base's own kept
lists (outputs/dsbase_final/s0)?  The rule: mean number kept within 21.2 +/- 5 and held-out recall
within 0.047 +/- 0.02 of the baseline's kept lists. A failed check stops the E24 analysis, so this
script reads the pool arm only; it does not open outputs/filter_expanded.

  python scripts/e24_replication_check.py
writes results/e24/replication_check.csv (one row per query) and replication_check.md.
"""
from __future__ import annotations

import glob
import json
import os
import re
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pilot_selection import load_graph  # noqa: E402
from tune_selection import kept_indices  # noqa: E402

KEPT_TOL, RECALL_TOL = 5.0, 0.02


def main():
    out = "results/e24"
    os.makedirs(out, exist_ok=True)
    dev = {os.path.basename(os.path.normpath(d)).split("_")[1][:10] for d in glob.glob("pools/qwen3-8b-awq_k50/*/")}
    rows = []
    for d in sorted(glob.glob("outputs/filter_pool/s0/*/")):
        name = os.path.basename(os.path.normpath(d))
        aid = re.search(r"(\d{4}\.\d{4,5})", name).group(1)
        g, _ = load_graph(f"data/graphs_small/{aid}.json")
        st = json.load(open(d + "stats.json"))
        mine = pd.read_csv(d + "kept.csv").node.tolist()
        base = kept_indices(g, "outputs/dsbase_final/s0") or []
        nk = {int(k): v for k, v in g["gt"]["node_keys"].items()}
        n = max(g["gt"]["n_cited_in_related_work"], 1)

        def rec(S):
            return len({nk[i] for i in S if i in nk}) / n

        union = set(mine) | set(base)
        rows.append({
            "query": name, "split": "design" if aid in dev else "held-out", "n_candidates": st["n_candidates"],
            "kept_harness": len(mine), "kept_baseline": len(base),
            "recall_harness_full_list": rec(mine), "recall_harness_at_B": rec(mine[:len(base)]), "recall_baseline": rec(base),
            "jaccard_with_baseline": len(set(mine) & set(base)) / max(len(union), 1),
            "prompt_tokens": st["usage"]["physical_usage"]["prompt_tokens"],
            "completion_tokens": st["usage"]["physical_usage"]["completion_tokens"], "seconds": st["seconds"],
        })
    df = pd.DataFrame(rows)
    df.to_csv(f"{out}/replication_check.csv", index=False)

    ho = df[df.split == "held-out"]
    kept_h, kept_b = ho.kept_harness.mean(), ho.kept_baseline.mean()
    rec_h, rec_b = ho.recall_harness_at_B.mean(), ho.recall_baseline.mean()
    ok_kept, ok_rec = abs(kept_h - kept_b) <= KEPT_TOL, abs(rec_h - rec_b) <= RECALL_TOL
    cols = ["n_candidates", "kept_harness", "kept_baseline", "recall_harness_full_list", "recall_harness_at_B",
            "recall_baseline", "jaccard_with_baseline", "prompt_tokens", "completion_tokens", "seconds"]
    means = df.groupby("split")[cols].mean()
    lines = [
        "# E24 replication check (pool arm only)", "",
        f"Queries with a harness output: {len(df)} of 63 ({len(ho)} held-out, {len(df) - len(ho)} design).", "",
        "| criterion (held-out queries) | harness | baseline's own kept lists | difference | limit | passed |",
        "|:--|:--|:--|:--|:--|:--|",
        f"| papers kept per query (mean) | {kept_h:.1f} | {kept_b:.1f} | {kept_h - kept_b:+.1f} | ±{KEPT_TOL:.0f} | {'yes' if ok_kept else 'no'} |",
        f"| recall of human-cited references at B = kept | {rec_h:.3f} | {rec_b:.3f} | {rec_h - rec_b:+.3f} | ±{RECALL_TOL} | {'yes' if ok_rec else 'no'} |",
        "",
        f"Result: {'passed' if ok_kept and ok_rec else 'FAILED'}. "
        + ("" if ok_kept and ok_rec else "By the rule the E24 analysis stops here: the expanded arm is not read until the harness matches the baseline's wrapper."),
        "",
        f"Share of queries where the harness returns the maximum of 30 papers: {(df.kept_harness == 30).mean():.2f} "
        f"(baseline: {(df.kept_baseline == 30).mean():.2f}).", "",
        "Means per split:", "",
        "| split | " + " | ".join(cols) + " |", "|:--|" + "|".join([":--"] * len(cols)) + "|",
    ]
    for split, r in means.iterrows():
        lines.append(f"| {split} | " + " | ".join(f"{r[c]:.3f}" if r[c] < 10 else f"{r[c]:,.1f}" for c in cols) + " |")
    open(f"{out}/replication_check.md", "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
