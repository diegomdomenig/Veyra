# AL1 · `fda_decision_reaction_drift`: the reaction to an FDA decision continues

*Round 2, 2026-12-18, on the rebuilt panel. Code: `src/veyra/research/alphas/r2/alternative.py` (new module). 35 expressions, all `r2_al1_fda_decision_reaction_drift[__variant]`.*

## 1. Mechanism

An FDA approval or rejection changes a drug company's value by an amount analysts take weeks to settle (label, launch timing, pricing). The catalogue reads the first two-day move as an under-reaction and trades its continuation. It signs each decision by the market's own reaction, `RZ`, which fixes the old `dx_fda_approval_drift`: that alpha took every approval as good news.

**Events** (`data/clean/alt/fda`):
- Material approvals: `material` and `status = AP`, i.e. original NDA/BLA approvals and efficacy supplements.
- Complete response letters (`letter_type = COMPLETE RESPONSE`).
- Rows known by 2023-12-31 only.
- Decisions of one company on one session are one event. The catalogue's 5-session rule (keep the larger |RZ|) is applied causally: a later, larger event replaces the earlier one from its own start row. Nothing is removed retroactively (see the leak section).
- In 2012-2021: about 875 approval company-days and 32 letters on universe lines. They are mostly big pharma: median market cap $108bn, MRK, JNJ, BMY, PFE, ABBV and GILD lead.

**Reaction** (catalogue D2):
- `ar` = return minus the equal-weighted mean of the universe members in the same 2-digit SIC (at least 8 members, else all members).
- `REACT = ar[k−1] + ar[k]`, where k is the `known` session (the session after the action date).
- `RZ = REACT / (√2·σ63[k−1])`, with σ63 the standard deviation of `ar` over k−64..k−2.
- The score starts at row k+1. `__ap_early` uses the 15:30 snapshot of k and starts at row k.

**Score** (catalogue D3/D4):
- `E_drug`: a company with any mapped approval row, letter or lead-sponsor interventional trial registration known in the trailing 1,008 sessions. The catalogue's 5 years are capped by decision 12. About 180 names a day.
- Names in `E_drug` without a live event score 0; names outside it are NaN.
- Sessions with fewer than 3 live names (or fewer than 30 in E) get **no score (NaN)**. The catalogue's literal "0 for all" is a bug under the evaluator; see section 3, point 6.

**Data fix inside the module (`_remap`).** The clean table's matcher leaves FDA abbreviations unmapped: "SAREPTA THERAPS INC", "HERON THERAPS INC", "ACADIA PHARMS INC", "KARYOPHARM THERAPS", "GLOBAL BLOOD THERAPS", "TG THERAPS", "ESPERION THERAPS INC", "KERYX BIOPHARMS" and others.
- I spell the abbreviations out (THERAPS, PHARMS, PHARMA, BIOPHARMS, HLTHCARE, LABS, BIOSCI(S), PRODS, INTL) and re-run the project's own `veyra.alt.sponsors.Matcher` on rows that were unmapped. The rules and dates are the same; only the name is spelled out.
- This adds 74 material approvals in 2008-2021, all small and mid-cap biotechs. They include the largest reactions in the sample (Sarepta's Exondys 51 on 2016-09-19, RZ 13.5).
- `__nomap` and `__ap_avol_nomap` keep the clean mapping for comparison.
- The fix belongs in `alt/sponsors.py` (`GENERIC` or abbreviation expansion). I did not touch it. BDSI (BioDelivery Sciences) still needs an alias.

**Leak checks.** `leak.check_alpha` on the real tables reports all 35 as "untestable" (event tables keyed by real ids; constant score on the synthetic panel).
- I re-ran all three checks (same-day, future rows, 4-year look-back) with `_fda_rows` and `_presence_rows` monkeypatched to synthetic decisions on the synthetic panel's ids:
  - known dates on the synthetic sessions, 10% on a weekend;
  - random kind, `orig` and `after_crl`.
- This tests all panel-side code: `ar`, σ63, `avol`, the 15:30 reaction, the dedupe, the placement and the live-name rule.
- The first run caught a real leak, which is fixed. The 5-session dedupe had deleted an earlier event when a larger one arrived later, so the score at rows before the later event changed with its close.
- After the fix, all pass, with denser seeds where a variant was too sparse to test. One exception: `__ap_avol3`'s look-back check stays untestable, because synthetic volume rarely triples. Its code path is the same as `__ap_avol`, which passes.
- `pytest tests/test_alpha_lookback_static.py tests/test_alpha_map.py` passes (FILE_TAGS entry `r2/alternative.py: (al, px)` added).
- Scripts: `leakcheck.py`, `leakcheck2.py` in the scratch folder.

## 2. Expressions tried (`ex`, 2012-2021)

Each cell: gross Sharpe at the best-gross half-life (h) · gross at h0 · residual Sharpe after momentum and reversal · IC t (NW, all names) · turnover · net Sharpe. Styled = industry + styles (the headline); plain = industry only. Rank transform, rank sizing, `E_drug` control group, DECAY 20, events signed by clip(RZ, ±4) unless stated.

"Live" is the share of sessions with a score (at least 3 live names), with the mean number of live names on those sessions.

**First batch: the catalogue's variants and my planned readings.**

| Suffix | What is different | Why | Styled | Plain |
|---|---|---|---|---|
| (none) | approvals + letters, x = clip(RZ) where \|RZ\| ≥ 1 (live 40%, 3.9 names) | catalogue main (a) | 0.19 (h40) · −0.12 · 0.17 · −0.4 · 0.043 · 0.07 | 0.13 (h40) · −0.05 · 0.11 · −1.7 · 0.032 · 0.06 |
| `__hold10` | HOLD 10 | variant (b) | −0.02 (h40) · −0.15 · −0.02 · −1.7 · 0.036 · −0.12 | 0.10 (h0) · 0.10 · 0.16 · −0.5 · 0.027 · 0.02 |
| `__d40` | DECAY 40 (live 75%) | variant (c) | 0.15 (h20) · −0.30 · 0.12 · 1.4 · 0.041 · 0.04 | 0.16 (h20) · −0.37 · 0.14 · −0.8 · 0.041 · 0.09 |
| `__ap` | approvals only (live 35%) | variant (d); letters are hindsight-selected (section 7) | 0.32 (h40) · −0.26 · 0.29 · 0.2 · 0.042 · 0.21 | 0.21 (h40) · −0.20 · 0.18 · −1.7 · 0.031 · 0.14 |
| `__crlclear` | letters + approvals of applications with an earlier letter | variant (e) | never 3 live names: no score | — |
| `__ap_cont` | no \|RZ\| threshold (live 93%, 6.3 names) | breadth | 0.10 (h40) · −0.04 · 0.00 · 0.7 · 0.052 · −0.06 | 0.13 (h40) · 0.04 · 0.10 · −0.7 · 0.044 · 0.03 |
| `__ap_early` | reaction to 15:30 of k, start at k | enter a day earlier | 0.35 (h20) · −0.27 · 0.31 · 0.9 · 0.046 · 0.23 | 0.25 (h40) · −0.31 · 0.23 · −1.5 · 0.031 · 0.19 |
| `__ap_unsigned` | x = +1 per approval | control: the old unsigned idea | 0.07 (h5) · 0.06 · 0.17 · −1.4 · 0.029 · −0.10 | −0.06 (h5) · −0.12 · 0.09 · 3.3 · 0.056 · −0.15 |
| `__ap_few` | companies with ≤ 3 earlier material approval days | catalogue: stronger there | 0.38 (h20) · 0.01 · 0.37 · 1.8 · 0.011 · 0.34 | 0.38 (h20) · −0.24 · 0.37 · 1.7 · 0.009 · 0.36 |
| `__ap_univ` | whole universe as the zero group | does the control group matter? | 0.36 (h40) · −0.35 · 0.31 · −1.4 · 0.041 · 0.24 | 0.24 (h40) · −0.11 · 0.20 · −2.2 · 0.030 · 0.17 |
| `__ap_z` | z transform | let the reaction size weight | 0.28 (h40) · −0.29 · 0.25 · 0.3 · 0.043 · 0.17 | 0.21 (h40) · −0.23 · 0.17 · −1.2 · 0.031 · 0.14 |
| `__nomap` | catalogue main, clean mapping only | effect of the abbreviation re-map | 0.01 (h40) · −0.21 · −0.00 · −0.5 · 0.040 · −0.10 | −0.06 (h40) · −0.14 · −0.07 · −1.9 · 0.030 · −0.13 |

**Second batch: after the diagnosis that the reaction is mostly noise (section 3).**

| Suffix | What is different | Why | Styled | Plain |
|---|---|---|---|---|
| **`__ap_avol`** | approvals with doubled dollar volume on k−1 or k, x = clip(RZ) (live 16%, 3.5 names) | **main**: the market noticed the decision | **0.41 (h60) · 0.33 · 0.34** · 0.4 · 0.033 · 0.33 | 0.43 (h0) · 0.43 · 0.40 · 1.3 · 0.035 · 0.35 |
| `__ap_r2_d40` | \|RZ\| ≥ 2, DECAY 40 | beyond noise | 0.23 (h40) · 0.04 · 0.24 · −0.3 · 0.020 · 0.17 | 0.22 (h60) · 0.05 · 0.18 · 0.6 · 0.014 · 0.18 |
| `__ap_cont_d40` | no threshold, DECAY 40 | breadth | 0.01 (h40) · −0.40 · −0.07 · 2.1 · 0.046 · −0.13 | −0.03 (h60) · −0.35 · −0.09 · −1.7 · 0.034 · −0.12 |
| `__ap_late` | catalogue x from k+21 to k+40 | does the drift come late, or reverse? | 0.42 (h40) · −0.08 · 0.41 · 2.2 · 0.040 · 0.32 | 0.35 (h40) · −0.31 · 0.28 · 0.9 · 0.030 · 0.29 |
| `__ap_orig` | original NDA/BLA approvals only | a new drug, not a supplement | −0.02 (h60) · −0.18 · −0.02 · −0.0 · 0.025 · −0.09 | 0.01 (h60) · −0.13 · −0.06 · −0.2 · 0.018 · −0.03 |
| `__ap_univ_d40` | universe control, DECAY 40 | plateau of `__ap_univ` | 0.35 (h40) · −0.39 · 0.30 · 0.1 · 0.043 · 0.22 | 0.25 (h40) · −0.35 · 0.21 · −0.7 · 0.032 · 0.18 |
| `__ap_univ_cont` | universe control, no threshold | breadth | 0.19 (h40) · −0.18 · 0.07 · −0.1 · 0.050 · 0.01 | 0.13 (h40) · −0.07 · 0.10 · −0.1 · 0.042 · 0.02 |
| `__ap_d63` | DECAY 63 | longer window | 0.35 (h40) · 0.01 · 0.34 · 2.0 · 0.040 · 0.24 | 0.18 (h20) · −0.12 · 0.15 · 2.0 · 0.036 · 0.12 |

**Third batch: robustness of the volume-confirmed reading.**

| Suffix | What is different | Why | Styled | Plain |
|---|---|---|---|---|
| `__ap_avol15` | volume ≥ 1.5x (live 35%) | threshold plateau | 0.07 (h60) · −0.10 · 0.05 · 0.5 · 0.041 · −0.03 | −0.12 (h60) · −0.15 · −0.12 · 0.9 · 0.031 · −0.18 |
| `__ap_avol3` | volume ≥ 3x | threshold plateau | 0.11 (h0) · 0.11 · 0.14 · −0.4 · 0.011 · 0.05 | 0.22 (h0) · 0.22 · 0.25 · 2.3 · 0.010 · 0.18 |
| `__ap_avol_d10` | DECAY 10 (live 4%, 3.3 names) | the IC peaks at lags 2-6 | 0.65 (h0) · 0.65 · 0.68 · 0.8 · 0.019 · 0.54 | 0.57 (h0) · 0.57 · 0.60 · 1.6 · 0.018 · 0.50 |
| `__ap_avol_d40` | DECAY 40 (live 43%) | window plateau | 0.29 (h40) · −0.06 · 0.26 · 0.7 · 0.041 · 0.20 | 0.23 (h5) · −0.04 · 0.17 · 0.4 · 0.039 · 0.16 |
| `__avol` | approvals + letters, volume-confirmed | catalogue event set | 0.32 (h0) · 0.32 · 0.25 · −0.1 · 0.043 · 0.19 | 0.45 (h0) · 0.45 · 0.43 · 1.3 · 0.041 · 0.36 |
| `__ap_avol_univ` | universe control | control group | 0.52 (h60) · 0.24 · 0.46 · −0.6 · 0.031 · 0.43 | 0.41 (h0) · 0.41 · 0.38 · 1.1 · 0.022 · 0.35 |
| `__ap_avol_thr` | volume-confirmed and \|RZ\| ≥ 1 | the catalogue's threshold on top | 0.11 (h60) · −0.23 · 0.04 · 1.1 · 0.020 · 0.06 | 0.11 (h60) · −0.28 · 0.03 · 0.8 · 0.014 · 0.08 |
| `__ap_novol` | reactions **without** doubled volume | diagnostic complement | 0.14 (h20) · 0.05 · 0.06 · 0.9 · 0.061 · −0.04 | 0.15 (h60) · 0.03 · 0.12 · −1.9 · 0.035 · 0.05 |
| `__ap_avol_z` | z transform | weight | 0.59 (h60) · 0.34 · 0.53 · 1.1 · 0.034 · 0.52 | 0.51 (h60) · 0.42 · 0.44 · 0.7 · 0.024 · 0.46 |
| `__ap_avol_nomap` | clean mapping only | does it rest on the re-map? | 0.58 (h60) · 0.26 · 0.52 · 0.4 · 0.030 · 0.51 | 0.56 (h60) · 0.23 · 0.49 · 0.2 · 0.021 · 0.51 |

**Fourth batch: is it the volume, or which sessions trade?**

| Suffix | What is different | Why | Styled | Plain |
|---|---|---|---|---|
| `__ap_rzvol` | x = clip(RZ)·clip(avol, 0, 2), all approvals | a continuous volume weight instead of a threshold | 0.10 (h40) · 0.02 · 0.07 · 1.0 · 0.048 · −0.03 | 0.03 (h40) · −0.08 · 0.01 · 0.5 · 0.038 · −0.06 |
| `__ap_rzvol_d10` | same, DECAY 10 | short window | 0.17 (h40) · −0.10 · 0.14 · 1.5 · 0.045 · 0.04 | 0.08 (h40) · −0.36 · 0.04 · −1.0 · 0.034 · −0.00 |
| `__ap_avol_live1` | `__ap_avol` scored on every session with a live event | without the 3-live-names rule | 0.03 (h60) · −0.31 · −0.01 · 0.7 · 0.044 · −0.07 | −0.15 (h60) · −0.18 · −0.20 · 1.9 · 0.032 · −0.22 |
| `__ap_avol_d10_live1` | `__ap_avol_d10`, same | same | −0.03 (h60) · −0.23 · −0.07 · 0.4 · 0.044 · −0.13 | −0.12 (h60) · −0.27 · −0.17 · 0.0 · 0.032 · −0.19 |
| `__ap_avol15_live1` | `__ap_avol15`, same | same | 0.13 (h20) · −0.00 · 0.08 · 0.8 · 0.060 · 0.01 | −0.01 (h0) · −0.01 · −0.04 · 1.5 · 0.134 · −0.13 |

## 3. What I learned

1. **The catalogue's form is flat, and so is the event-level drift.** The main expression gives 0.19 styled at h40 and −0.12 at h0.
   - An event study on `ex` (approvals, industry-adjusted CARs) finds no continuation. The slope of the CAR on clip(RZ) is −4 bp per unit RZ over sessions 1-5 (t −0.3) and −6 bp over sessions 6-20 (t −0.3).
   - Over sessions 21-40 it is −47 bp (t −2.2): mild reversal, not drift.
   - The smoothed versions are positive at h20-h60 and negative unsmoothed in almost every reading. The early IC lags are negative.
2. **Why: an FDA decision is rarely news in this universe.**
   - The mapped events are dominated by big pharma's efficacy supplements, which the market expects.
   - 32% of approvals have |RZ| ≥ 1, exactly what a normal variable gives by chance (31.7%). So the "reaction" the catalogue signs by is mostly the stock's ordinary noise on those two days.
   - Small companies, where an approval matters, are few: only 72 of 907 events are in the less liquid half of the universe.
   - The catalogue's predicted pockets don't rescue it:
     - original applications only (`__ap_orig`) −0.02;
     - few prior approvals (`__ap_few`) 0.38 at h20, but only 0.01 at h0, and the book is almost always empty (coverage 0.00).
3. **The decisions the market noticed carry a short drift.**
   - Requiring the reaction to come with at least double the 63-session mean dollar volume (`__ap_avol`) makes the IC positive at lags 1-7 (peak 0.016 at lag 3), negative after lag 8.
   - The gross is 0.41 styled at h60 and 0.33 at h0; 0.43 plain at h0.
   - Among these 148 events (6-29 a year), 57% have |RZ| ≥ 1, against 27% for the rest. The event-level slope over sessions 1-5 is +25 bp per unit (t 1.1).
   - The complement (`__ap_novol`) is about 0 (0.14 at h20, 0.05 at h0).
   - Shorter is better, in line with the IC: DECAY 10 0.65 (h0), 20 0.41, 40 0.29.
   - It holds in both neutralisations, with the universe as control (0.52), z-scored (0.59), on the clean mapping (0.58) and with letters added (0.32).
4. **But it is fragile, and I would not trust it.**
   - The volume threshold is no plateau: 1.5x 0.07, 2x 0.41, 3x 0.11.
   - Adding the catalogue's |RZ| ≥ 1 on top loses at h0 (−0.23).
   - A continuous volume weight (`__ap_rzvol`) is 0.10.
   - Most telling: the same score traded on every session with a live event, instead of only sessions with at least 3 live names, is −0.31 at h0 (`__ap_avol_live1`).
   - The 2x book is scored on only 16% of sessions (4% at DECAY 10), with 3-4 names. So these results depend on which sessions happen to have 3 volume-confirmed decisions live at once. That is a selection of days, not a property of the events.
   - The top 1% of name-days give 34% (best h) and 45% (h0) of absolute P&L.
5. **The re-map matters for the catalogue form but not for the volume reading.** `__nomap` 0.01 against 0.19 for the main expression; `__ap_avol_nomap` 0.58 against 0.41. The re-mapped small biotechs (Sarepta, Heron, Karyopharm) carry the largest reactions, and they reverse as often as they continue.
6. **A construction problem worth knowing for every sparse event thesis.**
   - The catalogue's D4 says "fewer than 3 live events: score 0 for all". My first runs did that. An all-zero row is still a score, so the evaluator's smoothing kept the last live session's book and rescaled it to full size through every dead session.
   - In the first `__ap_avol` run, RMTI was held 942 days from a 2015 approval, with weight 0.5 in April 2016.
   - The smoothed half-lives (h ≥ 2) were inflated: `__ap_avol` was 0.46 at h2 before the fix and is 0.28 after; `__ap_univ` changed little.
   - I rewrote dead sessions as NaN (no score). Smoothed scores then expire after two half-lives, and I re-ran all 35. All numbers in this report are after the fix; the h0 numbers did not change.
   - Other AL theses using D4 should do the same. IN1 already used NaN.

## 4. Robustness of the chosen ones

**`__ap_avol`** (main):
- Positive in both neutralisations (styled 0.41 at h60 and 0.33 at h0; plain 0.43 at h0) and at every half-life (0.14-0.41 styled).
- By year at h60, styled: 2012 1.23, 2013 0.01, 2014 −1.12, 2015 0.03, 2016 1.73, 2017 0.38, 2018 −0.66, 2019 −0.88, 2020 1.45, 2021 0.20 (7 of 10 at least 0).
- Plateau over the window (D10, D20, D40: 0.65, 0.41, 0.29) but not over the volume threshold (0.07, 0.41, 0.11), and gone without the 3-live-names rule (point 4).
- Factor exposure: momentum beta 0.11, reversal 0.11, residual 0.34. Against the 21-day reversal control (`r2_pr2_lowrisk_short_leg_kink__rev21_ctrl`), the reversal-21 beta is +0.02 at h60 (residual 0.40) and +0.14 at h0 (residual 0.23). It does not borrow 1-month reversal.
- Concentration: none of the top name-days is flagged `suspect`.
  - At h60 the largest is VRTX on 2012-05-07 (+55%, the Kalydeco combination data; 14% of P&L), held through smoothing from the 2012-02-01 approval. A real move, but not the FDA decision.
  - At h0 the largest are ESPR shorts in March 2020 (the reaction to its February 2020 approvals; 33%).

**Runners-up:**
- The catalogue's own form (no suffix) is the reference. Its plateau over windows is flat: D10 hold −0.02, D20 0.19, D40 0.15.
- `__ap_r2_d40` (|RZ| ≥ 2) gives 0.23; it is live on few sessions.

## 5. `cf` result (2022-2023, logged in `summary_cf.parquet`)

The three were first run on `cf` before the dead-session fix of section 3, point 6, and again once after it. Both runs are in the log; this table is the second. Picks were made on `ex` before either run and not changed.

| Expression | Styled: gross (h) · h0 · resid · IC t · net | Plain: gross (h) · h0 · net | By year (styled, best h) | Styled gross by half-life h0 → h60 |
|---|---|---|---|---|
| `__ap_avol` (main) | 1.06 (h10) · 0.85 · 1.06 · 1.4 · 0.96 | 1.01 (h10) · 0.64 · 0.94 | 2022 0.35, 2023 1.55 | 0.85, 0.48, 0.75, 1.06, 0.04, −0.27, −0.25 |
| (none), catalogue form | 0.55 (h0) · 0.55 · 0.56 · −1.5 · 0.25 | 0.98 (h5) · 0.82 · 0.86 | 2022 1.30, 2023 −0.22 | 0.55, 0.39, 0.21, 0.10, −0.19, −0.07, −0.88 |
| `__ap_r2_d40` | 0.53 (h60) · 0.47 · 0.52 · −0.3 · 0.48 | 0.67 (h0) · 0.67 · 0.61 | 2022 0.91, 2023 0.03 | 0.47, 0.02, −0.02, 0.32, 0.32, 0.06, 0.53 |

- All three are positive unsmoothed on `cf`. The main expression is positive in both years.
- Its `ex` preference for long smoothing (best at h60) does not carry over: on `cf` it is best at h10 and negative at h40-h60. That fits the short IC profile of point 3.
- These are two years of a book that is live on a few percent of sessions. I read them as consistent with `ex`, not as confirmation.

## 6. Recommendation

- **Main: `r2_al1_fda_decision_reaction_drift__ap_avol`.** Material FDA approvals whose two-day reaction came with at least double the usual dollar volume, signed by the reaction, clip(RZ, ±4), decayed over 20 sessions.
  - `ex`: styled 0.41 (h60), 0.33 (h0); residual 0.34; plain 0.43.
  - `cf`: 0.85 (h0), 1.06 (h10).
  - Fragile: no plateau over the volume threshold, and it depends on the catalogue's 3-live-names rule. Trade it unsmoothed or lightly smoothed (h0-h10), as the IC says.
- **Runners-up:**
  - The catalogue form (no suffix): the reference. Flat on `ex` (0.19 at h40, −0.12 at h0); 0.55 on `cf` at h0.
  - `__ap_r2_d40`: only reactions beyond noise (|RZ| ≥ 2). `ex` 0.23, `cf` 0.53.
  - Not run on `cf`: `__ap_avol_d10` (best `ex` number, 0.65 at h0, but scored on 4% of sessions).
- **Expressions tried:** 35, all kept in the registry.
- **For the user to judge:**
  - The thesis as written does not hold on this data. FDA decisions in a top-2,000 universe are mostly big-pharma supplements, and the "reaction" is noise for two thirds of them. The volume-confirmed reading is the only one with an edge, and it is thin and threshold-sensitive.
  - The catalogue's "Doubt it if large reactions reverse within 5 sessions" partly applies: the unsmoothed IC of the plain reading is negative at lags 1-5.
  - `__ap_late` (the catalogue score held from k+21 to k+40) gives 0.42 styled at h40 against the event-level 21-40 reversal. Smoothing makes it hard to read; I would not act on it.
- **Costs** (judge on gross): turnover is about 3-4% a day. `__ap_avol` net 0.33 styled on `ex`.

## 7. Harness gaps or data problems

- **Matcher abbreviations** (data, `alt/sponsors.py`): FDA abbreviations (THERAPS, PHARMS, BIOPHARMS, HLTHCARE, ...) leave universe companies unmapped: 74 material approvals in 2008-2021, among them Sarepta, Heron, Acadia, Karyopharm, Global Blood, TG, Esperion and Keryx. They are concentrated in the small biotechs the FDA theses target. My module re-maps them with the same matcher. A fix in the clean table would serve every FDA thesis (AL1-AL13). BDSI also needs an alias.
- **CRLs are hindsight-selected:** every mapped letter in 2012-2021 has `approval_status = Approved`. The FDA's file holds the letters of drugs that were later approved, so a letter in this data foretells an approval. The catalogue's main and `__avol` include them (about 30 events). The approval-only versions are the clean ones, and my picks are approval-only except the catalogue reference. Variant (e) (`__crlclear`) never reaches 3 live names.
- **D4's "score 0 for all" on dead sessions** freezes and rescales the last book under smoothing (section 3, point 6). This is not a harness bug, but the catalogue's wording leads into it. Worth a line in `implementation.md`: "no position for everyone" must be NaN, not 0.
- **Sparse theses and the 3-live-names rule:** with about 100 relevant decisions a year, the book holds 3-4 names on a minority of sessions. Results then depend on which sessions trade. The evaluator's Sharpe over all sessions, with zero P&L on dead ones, hides how few days carry it. A "share of sessions with a position" column in the summary would help.
- **D7 strict-match run:** 1,664 of 1,951 mapped material approvals use `alias` and only 94 `exact`, so a strict-only run has too few events to test. `__ap_avol_nomap` (the clean mapping without my re-map) is the stricter check I could run.

## 8. Correction 2026-12-18: sponsor mapping fixed in `alt/sponsors.py`; the CRL data is survivorship-biased

**Mapping.** The abbreviation fix this report asked for (section 7) is now in the shared matcher, and the clean FDA tables were rebuilt with it (`veyra health build --only fda`).
- `veyra.alt.sponsors.ABBREVIATIONS` spells out THERAPS, THERAP, PHARMS, PHARM, PHARMA, BIOPHARMS, HLTHCARE, HLTH, LABS, BIOSCI(S), PRODS, INTL, MEDCL and INDS. `Matcher.candidates` then runs the same rules, with the same date windows, on the spelled-out name.
- A prefix rule fires on the spelled-out name only if its head keeps a spelled-out word. As a generic tail the word would add guesses: this module's own re-map had mapped "EDISON THERAPS LLC" to Edison International (EIX), and an unrestricted rule also gives "DISCOVERY THERAP" to Discovery Communications.
- A `BDSI` alias was added: BDSI to 2022-03-22, Collegium (COLL) after. It adds 4 material approvals in 2014-2021.
- `map_events` now keeps one row per (event, security). Before, "exact" and "compact" tied in rank and both fired, so 312 approval rows (and 37 CRL, 2,676 recall, 3,532 device and 107 FAERS rows) were duplicated. AL1 de-duplicated its events, so it was not affected.
- The module's own `_remap` is retired: the main expressions read the clean mapping. `__nomap` and `__ap_avol_nomap` now map with the abbreviation rule turned off (`Matcher.expand_abbrev = False`), which reproduces the clean table as it was before. They keep their meaning.

**Match counts.** Material approvals (original NDA/BLA and efficacy supplements, status AP), mapped:

| | 2008-2021 | 2012-2021 | 2008-2023 |
|---|---|---|---|
| clean table before | 1,559 | 1,259 | 1,831 |
| this module's own re-map (what sections 2-6 used) | 1,602 | 1,295 | 1,880 |
| clean table now | 1,629 | 1,321 | 1,912 |

- No approval mapped before is lost or moved to another company.
- One wrong mapping is corrected: "SUPERNUS PHARMS" went to Indivior (INDV) from 2023-08, and now goes to Supernus.
- Compared with this module's re-map, the new table adds 31 material approvals (none lost). The re-map missed the truncated "THERAP", for example United Therapeutics (Tyvaso 2009, Orenitram 2013, Unituxin 2015), Halozyme, Corcept, PTC, Amicus, Horizon and Jazz's "JAZZ PHARMS THERAP". It also misses BDSI.
- **Sample check of new matches.** I read all 23 sponsor names behind the 77 new material approvals of 2008-2023: Sarepta, Heron, Acadia, Karyopharm, Global Blood, TG, Esperion, Keryx, United Therapeutics, Kyprolis under Onyx/Amgen, GE Healthcare, OSI, NPS, Akcea and others. The names are right. About 9 of the 77 are dated before the listed holder owned the drug:
  - ANI's six (Arimidex, Atacand and Vancocin supplements 2009-2011 put on BioSante's line, before the 2013 reverse merger);
  - Orbactiv 2014 (The Medicines Company's, held by Melinta now);
  - Ravicti 2013 (Hyperion's, Horizon's from 2015);
  - Emflaza 2017-02-09 (Marathon's; PTC bought it a month later).

  This is the table's known caveat that the sponsor is the current application holder (`sponsor_current`). It applies to the old mapping too and is not new with this fix.

**Re-run on `ex` (styled h0 gross, old → new; plain in brackets).** All 35 AL1 expressions were re-run.
- Unchanged: the main `__ap_avol` 0.33 → 0.33 (0.43 → 0.43; best 0.41 at h20 both times), `__ap_avol_d10` 0.65 → 0.65, `__ap_avol_z` 0.34 → 0.34, `__ap_avol_univ`, `__ap_avol3`, `__ap_avol_thr`, `__avol` 0.32 → 0.32, `__ap_few`, and both `__nomap` versions (−0.21 → −0.20, 0.26 → 0.26).
- Changed by up to 0.13:

  | Expression | Styled h0 | Plain h0 | Styled best |
  |---|---|---|---|
  | catalogue main | −0.12 → −0.20 | −0.05 → −0.15 | 0.19 → 0.20 |
  | `__ap` | −0.26 → −0.35 | −0.20 → −0.31 | 0.32 → 0.32 |
  | `__d40` | −0.30 → −0.43 | | |
  | `__hold10` | −0.15 → −0.02 | | |
  | `__ap_unsigned` | 0.06 → −0.07 | | |
  | `__ap_late` | −0.08 → −0.19 | | 0.42 → 0.46 |
  | `__ap_univ_d40` | −0.39 → −0.51 | | |
  | `__ap_z` | −0.29 → −0.38 | | |
  | `__ap_avol_d40` | −0.06 → −0.16 | | 0.29 → 0.09 |
  | `__ap_d63` | 0.01 → −0.08 | | |
  | `__ap_novol` | 0.05 → 0.10 | | |
  | `__ap_rzvol_d10` | −0.10 → −0.05 | | 0.17 → 0.25 |

- **The main would not change.** Its numbers are identical to two decimals, so the added approvals gave it no new live, volume-confirmed position. The broader readings move down a little with the added small biotechs (section 3 point 5 already noted that their large reactions reverse as often as they continue).
- Sections 2-6 keep the numbers as run; the stored `ex` results are now the new ones. `cf` was not re-run.

**CRLs: what the source covers.** `crls.parquet` is openFDA's `transparency/crl`, letters FDA itself published from 2025-07-10.
- Among letters dated to 2023, 295 of 297 have `approval_status = Approved`. 2 are "Unapproved" (2020 and 2023), and neither maps to a universe company.
- 2009-2023 hold 1-48 letters a year: 80 complete response letters to 2023 map to universe lines, 82 letters of all types.
- So the file holds the letters of applications that were approved later, which is a hindsight-selected sample. A letter in this data says the drug will be approved, which no one knew on the letter date. Section 7 said this already; the coverage check confirms it for every year, not only 2012-2021.

**Registered alphas that read CRLs.**
- As events, signed by the reaction: AL1's catalogue main, `__hold10`, `__d40`, `__crlclear` (never scores), `__nomap` and `__avol`. The other 29 AL1 expressions use approvals only.
- As membership of the eligible set E_drug: every AL1 expression, AL23 through E_fda (all 40), and AL32 (all 34). There a letter only adds a company to the control group in the trailing 1,008 sessions. Nearly all such companies are in E_drug anyway, through approvals or trials. The bias there is small but not zero.

**A non-biased source.**
- FDA did not publish letters before July 2025, so no historical FDA file covers letters of drugs that were never approved.
- The point-in-time record is the company's own disclosure: 8-K and press releases. The project's Benzinga news (`data/clean/benzinga/news.parquet`, individual licence) has 377 headlines mentioning a complete response letter in 2009-2023, about 26-55 a year from 2012. That is a usable, outcome-neutral event set once it is matched to tickers and screened.
- EDGAR full-text search of 8-Ks is the other route.
- Neither needs a new download for the Benzinga route. Building it is a new task for the owner to approve.
