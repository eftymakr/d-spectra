"""One-off: bring results_template_v2.md from the Nov 6 state to Nov 29 (E23, bug 5, corrected judged run).
Starts from results_template_v2.pre_nov27.md so it can be rerun."""
import re

S = "/tmp/claude-1019/-home-eftychia-Spectra/18196075-5232-4277-9254-16a13fe9b9fa/scratchpad"
t = open(f"{S}/results_template_v2.pre_nov27.md").read()


def rep(old, new, count=1):
    global t
    assert t.count(old) >= 1, old[:80]
    assert count is None or t.count(old) == count, (t.count(old), old[:80])
    t = t.replace(old, new)


def after_line(prefix, new):
    """Insert `new` after the single line starting with `prefix`."""
    global t
    lines = t.split("\n")
    hits = [i for i, x in enumerate(lines) if x.startswith(prefix)]
    assert len(hits) == 1, (prefix, hits)
    lines.insert(hits[0] + 1, new)
    t = "\n".join(lines)


def before_line(prefix, new):
    global t
    lines = t.split("\n")
    hits = [i for i, x in enumerate(lines) if x.startswith(prefix)]
    assert len(hits) == 1, (prefix, hits)
    lines.insert(hits[0], new)
    t = "\n".join(lines)


# ---- header and correction notice
rep("state as of Nov 6, 2026.", "state as of Nov 29, 2026: sections 3.24–3.25, bug 5 and the notes that point to them were added on Nov 27–29; everything else is as of Nov 6.")
after_line("*Eftychia Makri and Mateo Bastidas", """
> **Correction (Nov 24–29; bug 5, section 4).** Every report our writer produced on Nov 2–6 was cut at 512 generated tokens per model call. The judged numbers in summary items 19–20, sections 3.20–3.21 and section 5 item 4 therefore come from truncated reports; they are kept below as run and marked. The corrected rerun for search seed 0 is section 3.25: the nugget-coverage tie between our methods and the baseline holds, the oracle now separates from the baseline after Holm, and the statement that the judge is the limit is withdrawn. Nothing on recall (sections 3.1–3.19 and 3.22–3.24) is affected.""")

# ---- summary table and list
after_line("| E22 | The sparsification frontier |", "| E23 | Selection on the half-density graphs | All 63 graphs with half of the citations, three random thinnings, refitted | Does the capacity control that helps prediction at half density (E22) also help selection there? |")
after_line("| E18 | The fitted modes as the report's taxonomy | The t", "| Judged, corrected | The writer rerun without the 512-token cap (bug 5) | Seed 0, the 43 held-out queries, 8 systems, same writer and judge | Do the judged conclusions survive complete reports? |")
rep("Items 1–18 and 21–23 are on the proxy metric", "Items 1–18 and 21–24 are on the proxy metric")
rep("the same local judge (sections 3.20–3.21).", "the same local judge (sections 3.20–3.21). **Items 19–20 were computed on reports cut short by bug 5; item 25 is the corrected rerun.**")
after_line("23. **E22: capacity control starts to matter", """24. **E23: at half density, the smaller model that predicts better selects worse.** On three random thinnings to half the citations, choosing η by held-out links (d_ev 7.4 instead of 30.3) lowers D-SPECTRA's held-out recall from 0.128 to 0.099 (7 wins / 25 losses, Holm p = 0.004); d_ev = 8 and the query link are not significantly different from η = 0. The model-based link scores lose less from thinning than the count-based ones (SPECTRA co-citation 0.168 → 0.154, USVT co-citation 0.175 → 0.148) and become nominally the best, not significantly (+0.008, Holm p = 0.23). E22's capacity benefit is confined to prediction.
25. **Judged, corrected (bug 5): the tie between the methods holds on complete reports, and the oracle separates.** With the cap removed (introductions of 520–569 words instead of 385–406), seed 0, 43 held-out queries: nugget coverage is 0.052 for the baseline, 0.048–0.071 for our six methods (every Holm p = 1.0; D-SPECTRA −0.001, 5 wins / 5 losses) and 0.144 for the oracle (+0.091, 15 / 2, Holm p = 0.005; on the truncated reports +0.046, Holm 0.087). Reference coverage is above the baseline for every graph method (+0.074 to +0.103, uncorrected p ≤ 0.007) and coverage relevance by +0.19 to +0.25. Item 19's tie stands for the methods; its explanation does not: this writer and judge do resolve a retrieval difference as large as the oracle's once the reports are complete. Seeds 1–2 are not rerun, and Mateo's GPT-4.1 rejudge of the corrected reports is pending.""")

# ---- section 1, step 5
rep("Not done: seeds 1–2 through the writer and judge, ", "Seeds 1–2 were judged on Nov 5–6, on truncated reports (bug 5); the corrected rerun covers seed 0 (3.25). Not done: ")

# ---- section 2
before_line("### The judged evaluation: every frozen list through the same writer and judge", """### E23. Selection on the half-density graphs

E22 found one density, half the benchmark's citations, at which the smaller model predicts held-out citations better, and its rule excluded selection reruns. E23 runs them: is the model that capacity control chooses also the better selector there?

- **Rules, written before the run** (`rules/e23_sparse_selection_rules.md`, Nov 18). The 63 seed-0 graphs with half of the citations kept, three random thinnings (edge seeds 0–2); fits at d_ev = 8, η = 0 and η by held-out links (the E8 grid), rank 32, 6,000 epochs; every selector, including the model-free ones, sees only the thinned graph; recall of the human-cited references at B = kept, averaged over the thinnings; 43 held-out queries, paired Wilcoxon, Holm over six comparisons: P1 D-SPECTRA with η by held-out links against η = 0; P2 d_ev = 8 against η = 0; P3 query link + relevance on the held-out-links fit against the η = 0 fit; P4 SPECTRA co-citation on the held-out-links fit against USVT co-citation; P5 the query link on that fit against USVT co-citation; P6 D-SPECTRA on that fit against USVT. Predictions: the rule picks a negative η on most graphs; P1–P3 are null (within ±0.01); the model-based selectors lose less from thinning than the USVT-based ones. No other density or thinning scheme is tried, whatever the outcome.
- **Script check:** the same script at full density reproduces the seed-0 held-out recalls of 3.13 (D-SPECTRA 0.115, USVT 0.132, query link + relevance 0.168, USVT co-citation + relevance 0.175; `results/e23_check/`).
- **Code:** `scripts/e23_sparse_select.sh` (the fits, GPU 1) → `results/e23_k50_e{0,1,2}/operators/`; `scripts/sparse_select_e23.py` → `results/e23/` (`rows.csv`, `tests.csv`, `summary.md`, `reading.md`).
""")
before_line("### Decisions and settings", """### The corrected writer rerun (bug 5)

- **What was rerun:** `judge/run_writer.py` with every stage model passed explicitly (max_tokens 10,000, asserted), on the seed-0 lists of the eight systems that were judged on all three seeds (SPECTRA co-citation and E18's mode-taxonomy runs are not rerun), all 63 queries: `judge/writer_fix/s0/`, in the repository as `judge/inputs_fix/s0/`. Two design queries failed (the baseline's query 4 on the context window, the query link's query 19 on a timeout); the 43 held-out queries are complete for all eight systems.
- **Judge:** the same local Llama-3.1-70B and patch, on the held-out queries only (rows 20–62): nugget coverage, reference coverage, citation precision, claim coverage, coverage relevance. Organization is not rerun (0.5 on every report with this judge). Document importance is not available: the free OpenAlex key allows about 1,000 title lookups a day and the eight systems need over 3,000, and the runs that hit the limit are discarded by the rule written beforehand (`rules/docimp_rules.md`).
- **Rules:** those of the first judged run (`scratchpad/judged_rules.md`), unchanged: nugget coverage primary; each system against the baseline rerun, Holm over the seven; USVT co-citation + relevance against D-SPECTRA and against relevance only, Holm over 2; the other metrics without a claim.
- **Two judge-server failures on the way**, neither touching a score: my chain script waited on the server process and stalled for 23 hours (Nov 26–27), and one long report's claim-coverage request grew past 8,192 tokens and crashed vLLM 0.6.3 (fixed with `--max-seq-len-to-capture 12288`; the two affected metrics of two systems were rerun).
- **Code:** `judge/judge_fix_chain.sh`, `judge_fix_chain2.sh`, `judge_fix_chain3.sh` → `judge/results/writerfix_s0/`; `scripts/judged_fix_eval.py` → `results/judged_fix/` (`rows.csv`, `tests.csv`).
""")

# ---- section 3
after_line("### 3.20 The judged evaluation of the selection lists", """
> **These numbers come from truncated reports (bug 5, section 4).** They are kept as run. The corrected seed-0 rerun is 3.25; seeds 1 and 2 are not rerun.""")
before_line("## 4. Bugs found and fixed", """### 3.24 E23: selection on the half-density graphs

{{T:E23 recall at B = kept on the full graphs and with half of the citations...}}

{{T:E23 the pre-registered comparisons at half density...}}

**Takeaways (E23), scored against the rules.**

- **Prediction 1 (the rule picks a negative η) holds.** On 91% of the 189 fits, median η = −0.10; the chosen model has d_ev 7.4 against 30.3 at η = 0. This is E22's result again: at half density the small model is the better citation model.
- **Prediction 2 (no effect on selection) fails for D-SPECTRA, against the method.** Selecting with the model the rule chooses lowers D-SPECTRA's held-out recall from 0.128 to 0.099 (7 wins / 25 losses, Holm p = 0.004). Fixing d_ev = 8 costs 0.011 (Holm p = 0.19) and the query link loses 0.007 on the chosen fit (Holm p = 0.33). Per fit, the held-out AUC the chosen model gains over η = 0 does not predict the recall difference (ρ = −0.11, p = 0.12, n = 189).
- **Prediction 3 (the model-based selectors lose less from thinning) holds in direction, not in significance.** Losing half the citations costs USVT co-citation + relevance 0.028 and plain co-citation 0.023, against 0.014–0.015 for the SPECTRA link scores at η = 0, which become nominally the best selectors. SPECTRA co-citation on the chosen fit is +0.008 above USVT co-citation (21 / 12, p = 0.075, Holm 0.23). D-SPECTRA on the chosen fit is below USVT's mode coverage (−0.033, Holm p = 0.013).
- **Decision, by the rule.** No comparison in favour of capacity control is positive, so E22's benefit is confined to prediction: in the one regime where the smaller model predicts better, using it for selection costs recall. Better prediction and better selection come apart here as they did at full density (E13, E19), now with the sign reversed. No other density or thinning scheme was tried.

### 3.25 The judged evaluation on the corrected reports (bug 5)

Search seed 0, the 43 held-out queries, eight systems; the same writer without the 512-token cap, the same judge, and the rules of 3.20 (set-up in section 2).

{{T:Judged fix: scores on the corrected reports...}}

{{T:Judged fix: each method vs DeepScholar-base's own picks on nugget coverage, corrected reports...}}

{{T:Judged fix: USVT co-citation + relevance vs D-SPECTRA and vs relevance only on nugget coverage, corrected reports...}}

{{T:Judged fix: every metric vs DeepScholar-base's own picks, corrected reports...}}

{{T:Judged fix: the same lists before and after the fix...}}

**Takeaways (corrected reports).**

- **The tie between the methods and the baseline holds.** Nugget coverage is 0.052 for the baseline and 0.048–0.071 for the six methods; every difference is within +0.020 and every Holm p is 1.0. D-SPECTRA is at −0.001 (5 wins / 5 losses). The ordering is as before: query link + relevance and relevance only nominally highest, USVT co-citation + relevance nominally lowest and below relevance only (−0.023, Holm 0.096).
- **The oracle separates.** 0.144 against 0.053 on its 42 queries (+0.091, 15 wins / 2 losses, Holm p = 0.005). On the truncated reports the same test gave +0.046 and Holm 0.087. The oracle's reports gained the most from the restored text (0.089 → 0.144, 14 queries up and 1 down); the other lists moved by at most +0.012.
- **What this changes in 3.20's reading.** "A metric averaging 0.04–0.09 cannot resolve these differences" was half right. With complete reports this writer and judge do resolve a retrieval difference of the oracle's size, so the instrument is not blind. The differences between our methods and the baseline are not there on nugget coverage, at a sample that detects +0.09 and has no power for ±0.02.
- **Reference coverage and coverage relevance keep their direction and grow.** Every graph method is above the baseline on reference coverage (+0.074 to +0.103, uncorrected p ≤ 0.007; on the truncated reports +0.047 to +0.088) and on coverage relevance (+0.19 to +0.25). Claim coverage is 0.01–0.08 lower for the graph lists and citation precision within ±0.06, none significant.
- **Limits.** One search seed (seeds 1 and 2 are not rerun, so 3.20's three-seed tables remain truncated-report results); one writer and one local judge; document importance and organization unavailable. Mateo's GPT-4.1 rejudge (branch `pools-pilot`, `judge/gpt_rejudge/`, reported in the second progress report) judged the truncated Qwen reports in its Qwen column, so its comparison of the Qwen writer with GPT-4.1-mini mixes model strength with truncation; the corrected reports are in `judge/inputs_fix/s0/` for him to rejudge.

---
""")
# the template already has a '---' before section 4; drop the one that now precedes 3.24
rep("\n---\n\n### 3.24 E23", "\n### 3.24 E23")

# ---- section 4
rep("old results are kept in `results/pre_qrfix/` and the old selection lists in `selections/pre_qrfix/`.",
    "old results are kept in `results/pre_qrfix/` and the old selection lists in `selections/pre_qrfix/`. Bug 5 was in my writer script (`judge/run_writer.py`), found on Nov 24 while replicating DeepScholar-base's filter stage; the truncated reports and their scores are kept in `judge/writer/` and `judge/results/writer_s{0,1,2}/`.")
after_line("| 4 | **Sign flips in the QR orthonormalisation.**", "| 5 | **The writer capped every LLM call at 512 tokens.** DeepScholar-base's `Configs(lm=...)` derives its stage models after dropping the token limit, so each falls back to a 512-token default: the upstream bug Mateo's wrapper fixes (3.5), reintroduced by my writer script | Every Qwen-written report of Nov 2–6 (all systems, three seeds) ends mid-sentence: held-out introductions of 385–406 words against 520–569 once fixed, with 280–360 truncation warnings per system log | Pass every stage model explicitly with max_tokens 10,000 and assert it | **Every judged number on our writer's reports**: 3.20, 3.21, summary items 19–20, and the Qwen-writer column of Mateo's GPT-4.1 rejudge. Rerun and rejudged for seed 0 (3.25); seeds 1–2 not rerun. Nothing on recall is affected |")
before_line("**Leakage check after the fixes:**", """**What bug 5 changed.** For the lists compared with the baseline, nothing in the conclusion: the tie on nugget coverage and the gains on reference coverage and coverage relevance are the same on complete reports (3.25). For the oracle, the conclusion: its margin over the baseline doubled (+0.046 → +0.091) and now survives Holm, so the statements in 3.20 and section 5 that this judge cannot resolve retrieval differences are withdrawn. The baseline rerun's own scores barely moved (claim coverage 0.609 → 0.608), so the bug does not explain 3.11's gap between Mateo's reports and our rerun of the same lists.
""")

# ---- section 5
after_line("   - **E22 says where the flatness ends.**", "   - **E23 closes it for selection.** At that half density, the model the capacity rule chooses is the worse selector (D-SPECTRA 0.128 → 0.099, Holm p = 0.004). On this kind of data the penalty is a capacity control for prediction, not for selection.")
after_line("4. **The judged evaluation is done, and it does not change the conclusion;", "   - **Read with 3.25.** The numbers in this item come from reports cut at 512 tokens per call (bug 5). On the corrected seed-0 reports the tie between our methods and the baseline holds (0.048–0.071 against 0.052) and so do the reference-coverage and coverage-relevance gains, but the oracle separates (+0.091, Holm p = 0.005). The bullet below that calls the judge the limit is withdrawn: the instrument detects a difference of the oracle's size, and our methods do not produce one on nugget coverage.")
rep("   - The judge is the limit, not the methods:", "   - *(Withdrawn; see the first bullet.)* The judge is the limit, not the methods:")
rep("The writer and judge on search seeds 1 and 2 are running (section 7).", "The corrected writer (bug 5) has been run on search seed 0 only.")

# ---- section 6
rep("`main` holds the code and results up to E6 as of Oct 22; the bug-4 fix, E8–E16 and the refitted results are local and not yet pushed.",
    "`main` holds the code and results through E23 and the corrected reports (pushed Nov 16, 24 and 25); the judged results on the corrected reports (3.25) and this revision of the document are local until the next push. Mateo's GPT-4.1 rejudge is on branch `pools-pilot`.")
after_line("| E22 | `scripts/sparse_frontier.sh`", "| E23 | `scripts/e23_sparse_select.sh` → `results/e23_k50_e{0,1,2}/operators/`; `scripts/sparse_select_e23.py` → `results/e23/` (`rows.csv`, `tests.csv`, `summary.md`, `reading.md`), script check `results/e23_check/`; rules `rules/e23_sparse_selection_rules.md` |")
after_line("| Seeds 1 and 2 through the writer and judge |", """| The corrected writer rerun and its judging (bug 5) | `judge/run_writer.py` (fixed) → `judge/writer_fix/s0/` (in the repository: `judge/inputs_fix/s0/`); `judge/judge_fix_chain{,2,3}.sh` → `judge/results/writerfix_s0/`; analysis `scripts/judged_fix_eval.py` → `results/judged_fix/`; note `judge/BUG5_writer_truncation.md` |
| This document's sources | `docs/source/` (`results_template_v2.md`, `tables_all.md`, `fill_template.py`) |""")

# ---- section 7
lines = t.split("\n")


def swap(prefix, new):
    hits = [i for i, x in enumerate(lines) if x.startswith(prefix)]
    assert len(hits) == 1, (prefix, hits)
    lines[hits[0]] = new


swap("- **Judged, seeds 1 and 2: done", "- **Judged:** seeds 0–2 were judged on truncated reports (3.20); the corrected rerun is done for seed 0 (3.25). Open: the corrected writer and judge on seeds 1 and 2, and Mateo's GPT-4.1 rejudge of `judge/inputs_fix/s0/`.")
swap("- **Document importance:**", "- **Document importance:** not computed. The free OpenAlex key allows about 1,000 title lookups a day; the eight corrected systems need over 3,000, plus the human reference lists. It needs a lookup cache spread over about a week, or a few dollars of OpenAlex credit.")
swap("- **Commit and push:**", "- **Commit and push:** everything through E23 and the corrected reports is on `main`. Local only: `results/judged_fix/`, `scripts/judged_fix_eval.py`, the judge outputs on the corrected reports, and this revision.\n- **E24, the baseline's LLM filter on our expanded candidates** (`rules/e24_llm_filter_rules.md`): run with my harness, not analysed. Its replication check on the pool missed one of its two criteria (papers kept 26.5 against 21.1, limit ±5; recall 0.049 against 0.045 passed), and the rule stops the analysis until the harness matches Mateo's wrapper. 39 of the 43 held-out queries completed in the expanded arm.")
swap("- **Report:**", "- **Report:** the second progress report (Nov 18) predates bug 5 and E23; its section on the writer and judge needs the correction described in section 4.")
t = "\n".join(lines)
rep("the one thing not run there is a selection rerun on the half-density graphs, which the rule excluded and which E19–E20 argue would show nothing.",
    "the selection rerun on the half-density graphs is E23 (3.24): capacity control lowers recall there.")

open(f"{S}/results_template_v2.md", "w").write(t)
print("template written,", t.count("\n") + 1, "lines")
