"""Tables for E23 (results/e23/rows.csv, tests.csv) -> new_tables_e23.md"""
import pandas as pd
R = "/home/eftychia/Spectra/d-spectra/results"
L = {"scocite_rel_cv": "SPECTRA co-citation + relevance, eta by held-out links", "scocite_rel_eta0": "SPECTRA co-citation + relevance, eta = 0",
     "qlink_rel_eta0": "query link + relevance, eta = 0", "qlink_rel_cv": "query link + relevance, eta by held-out links",
     "usvt_cocite_rel": "USVT co-citation + relevance", "cocite_rel": "co-citation + relevance", "usvt": "USVT", "raw_svd": "raw SVD",
     "dspectra_eta0": "D-SPECTRA, eta = 0", "dspectra_d8": "D-SPECTRA (d_ev = 8)", "dspectra_cv": "D-SPECTRA, eta by held-out links",
     "most_cited": "most-cited", "relevance_only": "relevance only", "fixed_k": "fixed-k"}
half = pd.read_csv(f"{R}/e23/rows.csv"); full = pd.read_csv(f"{R}/e23_check/rows.csv")
def means(df):
    q = df.groupby(["arxiv_id", "split", "method"]).recall.mean().unstack("method")
    return q.xs("held-out", level="split").mean(), q.xs("design", level="split").mean()
hh, hd = means(half); fh, fd = means(full)
out = ["#### E23 recall at B = kept on the full graphs and with half of the citations (mean over 3 thinnings, then over queries)", "",
       "|  | held-out 43, all citations | held-out 43, half | change | design 20, half |", "|:--|:--|:--|:--|:--|"]
for m in hh.sort_values(ascending=False).index:
    out.append(f"| {L[m]} | {fh[m]:.3f} | {hh[m]:.3f} | {hh[m]-fh[m]:+.3f} | {hd[m]:.3f} |")
one = half.drop_duplicates(["arxiv_id", "edge_seed"])
out += ["", f"Half: {one.n_edges.mean():,.0f} citations per graph (mean), three random thinnings per graph; every method sees only the thinned graph. "
        f"The held-out-link rule picks eta < 0 on {(one.eta_cv < 0).mean():.0%} of the {len(one)} fits (median {one.eta_cv.median():+.2f}); mean d_ev {one.d_ev_cv.mean():.1f} "
        f"against {one.d_ev_eta0.mean():.1f} at eta = 0. The all-citations column is the same script on E8's fits (results/e23_check).", ""]
t = pd.read_csv(f"{R}/e23/tests.csv")
out += ["#### E23 the pre-registered comparisons at half density (held-out 43, paired Wilcoxon, Holm over 6)", "",
        "|  | comparison | difference | wins / losses | p | Holm p (6) |", "|:--|:--|:--|:--|:--|:--|"]
for _, x in t.iterrows():
    p = "<0.001" if x.p < 0.001 else f"{x.p:.3f}"
    out.append(f"| {x.test} | {L[x.a]} minus {L[x.b]} | {x['diff']:+.3f} | {x.wins} / {x.losses} | {p} | {x.holm:.3f} |")
open("new_tables_e23.md", "w").write("\n".join(out) + "\n")
print("\n".join(out))
