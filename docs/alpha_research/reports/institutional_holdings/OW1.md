# OW1 · `skill_trade_follow`: follow the trades of managers whose past trades worked

*Round-2 implementation, 2026-12-18, on the rebuilt panel (2008 float32). Code: `src/veyra/research/alphas/r2/institutional_holdings.py` (OW1 section). 29 expressions, all in the registry.*

## 1. Mechanism

A manager's information shows in what it *changes*, not in the book it carries. Managers whose disclosed buys beat their disclosed sells, over the quarter after the 13F became public, should keep doing so. Their new trades should be under-used, because few people score managers on trades. The score sums each active filer's latest quarterly trades, weighted by its point-in-time trade skill.

**Construction (catalogue S1-S8, as built):**
- **Reports.** For each filer and quarter q, the first full 13F report (original or restatement) known by 2023-12-31. Share rows only: no options, no PRN, no `suspect`. Text era to 2013-Q1, XML era after. NEW HOLDINGS amendments and later restatements are not added (a simplification; see section 7).
- **ACT filers:** 10-500 mapped positions. **CONC:** 10-60.
- **Trades.** T_fi = (shares_q − shares_{q−1} × split factor over (q−1, q]) × close at q. This is the dollar change in split-adjusted shares, so an unchanged position trades exactly 0. A trade needs the filer's report for q−1 known by k(f, q).
- **Trade size.**
  - τ = T / market cap at q, clipped at ±0.2.
  - Where our market cap is missing, the fallback is the security's 13F value in the q−1 reports known by S(q−1), over that quarter's median 13F-to-cap ratio, carried forward by the price change. Our market cap is missing for most names before 2011 and about 7% after.
- **Trade return** RT_f(q): long the buys (dollar-weighted), short the sells, summing sector-relative returns (2-digit SIC, at least 8 members) over S(q)+1 … S(q+1).
- **Skill.**
  - SKT = Σ of the last ≤ L quarters' RT / (n + 4), with n ≥ 6. Default L = 12, the most decision 12 allows: an epoch's skill reads holdings about 3.7 years back.
  - `sk` = SKT's percentile among the ACT filers of the epoch quarter.
  - Usable from S(q+1)+1. A quarter counts for skill only if its report was known before that epoch row.
- **ROLL clock.** A filer's trade quarter is live from k(f, q) for `hold` sessions (default 100). It ends earlier when any newer report of the filer is known, and in any case 200 days after the quarter end. Names nobody traded get 0. The catalogue scores z(X).

**Leak checks:**
- `leak.check_alpha` reports every OW1 alpha as "untestable on synthetic data" (holdings are read from disk against synthetic ids).
- I therefore ran an end-to-end **real-data truncation test** (`leakreal.py` in the scratch folder):
  - For a cut row r, every float panel field and the market cap were perturbed at rows ≥ r (row r included: the same-day test), and every filing known after date[r] was dropped.
  - The score on rows ≤ r must not change. Checked at 3 cuts (2013, 2018, 2022) on 9 constructions (main, snap, decay, late, dv, aum, book skill, no skill, L = 8), plus the robust-skill and `unsk`/hold-42 variants at 2019.
  - **The first version failed this test in three places, all fixed before any evaluation:**
    - A filer's live window ended at its *next quarter's* report even when a later quarter's report was known first (a late filing after the cut kept the old window alive).
    - The market-cap fallback used 13F totals that included reports known later.
    - A late filer's quarter entered its skill and the ACT population at an epoch before its report was public.
  - After the fixes, every difference on rows ≤ r is below 2e-10 (rounding).
- `tests/test_alpha_lookback_static.py` passes.

## 2. Expressions tried (`ex`, 2012-2021)

All names start with `r2_ow1_skill_trade_follow`. Each cell shows:
- gross Sharpe at the best-gross half-life (h);
- gross at h0;
- residual Sharpe after momentum and reversal (best-gross h);
- IC t (Newey-West);
- turnover at the best-gross h;
- net Sharpe (best-net h).

Styled = industry + beta, volatility and size (the headline); plain = industry only. All are z-transformed except `__rank`, `__tb_rank` and `__tb_h42_rank`.

| Suffix | What is different | Why | Styled | Plain |
|---|---|---|---|---|
| (none) | Σ (sk − 0.5)·τ, L 12, ROLL, live 100 | catalogue | 0.42 (h0) · 0.42 · 0.49 · 2.2 · 0.071 · −0.24 | 0.16 (h0) · 0.16 · 0.16 · 1.1 · 0.069 · −0.43 |
| `__l8` | L = 8 | variant (a) | 0.32 (h0) · 0.32 · 0.40 · 0.9 · 0.072 · −0.33 | 0.13 (h0) · 0.13 · 0.14 · 0.2 · 0.071 · −0.49 |
| `__snap` | SNAP clock (S(q) to S(q+1)) | variant (b) | 0.41 (h0) · 0.41 · 0.48 · 2.3 · 0.050 · −0.15 | 0.14 (h0) · 0.14 · 0.15 · 1.0 · 0.048 · −0.37 |
| `__top` | only sk ≥ 0.8, Σ τ | variant (c) | 0.39 (h0) · 0.39 · 0.49 · 2.4 · 0.066 · −0.06 | 0.34 (h0) · 0.34 · 0.42 · 1.3 · 0.063 · −0.12 |
| `__dv` | trade / (63 × dollar volume) | variant (d) | 0.05 (h0) · 0.05 · 0.09 · 2.0 · 0.069 · −0.56 | −0.20 (h0) · −0.20 · −0.19 · 1.1 · 0.067 · −0.73 |
| `__aum` | trade / filer's book (conviction) | what the manager bets, not what it buys of the firm | 0.23 (h10) · 0.16 · 0.35 · −0.4 · 0.041 · −0.41 | −0.31 (h20) · −0.34 · −0.24 · −0.9 · 0.035 · −0.62 |
| `__sign` | Σ (sk − 0.5)·sign(τ) | breadth of skilled buyers vs sellers | 0.22 (h60) · 0.17 · 0.13 · 1.2 · 0.026 · −0.32 | −0.24 (h60) · −0.45 · −0.30 · 0.7 · 0.025 · −0.62 |
| `__conc` | CONC filers only | catalogue predicts stronger | 0.49 (h0) · 0.49 · 0.59 · 1.8 · 0.063 · −0.07 | 0.31 (h0) · 0.31 · 0.34 · 0.6 · 0.060 · −0.22 |
| `__raw` | control: Σ τ of all ACT filers, no skill | does skill add anything? | 0.37 (h0) · 0.37 · 0.30 · 0.9 · 0.069 · 0.03 | 0.44 (h0) · 0.44 · 0.43 · 0.2 · 0.067 · 0.04 |
| `__low` | control: Σ τ of sk ≤ 0.2 | catalogue's doubt test | −0.08 (h60) · **−0.51** · −0.03 · **−2.5** · 0.030 · −0.45 | 0.12 (h60) · −0.33 · 0.15 · −2.2 · 0.029 · −0.22 |
| `__decay` | linear decay over the 100 sessions | event shape | 0.43 (h0) · 0.43 · 0.51 · 2.1 · 0.079 · −0.22 | 0.18 (h0) · 0.18 · 0.18 · 1.0 · 0.077 · −0.41 |
| `__late` | skip the first 5 sessions | copycat-pressure test | 0.47 (h0) · 0.47 · 0.55 · 2.2 · 0.107 · −0.27 | 0.26 (h0) · 0.26 · 0.26 · 1.1 · 0.106 · −0.43 |
| `__rank` | rank transform | shape | 0.35 (h0) · 0.35 · 0.39 · 1.8 · 0.065 · −0.52 | 0.13 (h0) · 0.13 · 0.13 · 1.2 · 0.064 · −0.63 |
| `__skb` | book skill SKB (old measure) | trades vs books | 0.42 (h0) · 0.42 · 0.34 · 1.6 · 0.071 · −0.20 | 0.43 (h0) · 0.43 · 0.32 · 0.2 · 0.069 · −0.08 |
| `__tb` | +τ for sk ≥ 0.8, −τ for sk ≤ 0.2 | diagnosis: main = top − low (point 2) | 0.62 (h0) · 0.62 · 0.70 · **3.3** · 0.069 · −0.00 | 0.43 (h0) · 0.43 · 0.46 · 2.4 · 0.067 · −0.15 |
| `__tb9` | deciles (0.9 / 0.1) | threshold plateau | 0.43 (h0) · 0.43 · 0.50 · 3.4 · 0.067 · −0.15 | 0.25 (h0) · 0.25 · 0.27 · 2.0 · 0.064 · −0.28 |
| `__tb7` | 0.7 / 0.3 | threshold plateau | 0.32 (h0) · 0.32 · 0.35 · 2.5 · 0.072 · −0.28 | 0.05 (h0) · 0.05 · 0.02 · 1.4 · 0.070 · −0.48 |
| `__unsk` | −τ for sk ≤ 0.2 only | fade the unskilled (the `__low` result, signed) | 0.51 (h0) · 0.51 · 0.52 · 2.5 · 0.066 · −0.05 | 0.33 (h0) · 0.33 · 0.30 · 2.2 · 0.064 · −0.20 |
| `__tb_conc` | `__tb`, CONC filers | | 0.61 (h0) · 0.61 · 0.72 · 1.3 · 0.064 · 0.05 | 0.44 (h0) · 0.44 · 0.49 · −0.2 · 0.061 · −0.08 |
| `__tb_l8` | `__tb`, L = 8 | L plateau | 0.26 (h0) · 0.26 · 0.33 · 0.1 · 0.070 · −0.36 | 0.15 (h0) · 0.15 · 0.16 · −0.3 · 0.068 · −0.43 |
| `__tb_l10` | `__tb`, L = 10 | L plateau | 0.31 (h2) · 0.29 · 0.31 · 1.6 · 0.053 · −0.29 | 0.11 (h2) · 0.09 · 0.07 · 0.7 · 0.052 · −0.43 |
| `__tb_rk` | `__tb`, robust skill (mean centred percentile of RT per quarter) | RT has fat tails (1%/99% at ±0.33) | 0.21 (h0) · 0.21 · 0.23 · 2.4 · 0.070 · −0.37 | 0.13 (h0) · 0.13 · 0.11 · 1.9 · 0.068 · −0.52 |
| `__tb_rank` | `__tb`, rank transform | shape | 0.68 (h0) · 0.68 · 0.72 · 3.1 · 0.062 · −0.22 | 0.44 (h0) · 0.44 · 0.44 · 2.4 · 0.061 · −0.38 |
| `__tb_h21` | `__tb`, live 21 | hold plateau | 0.63 (h60) · 0.30 · 0.67 · 1.8 · 0.041 · 0.13 | 0.52 (h60) · 0.02 · 0.53 · 0.9 · 0.040 · 0.04 |
| `__tb_h42` | `__tb`, live 42 | hold plateau | **0.75 (h5) · 0.74 · 0.84** · 2.5 · 0.076 · 0.08 | 0.60 (h5) · 0.55 · 0.64 · 2.0 · 0.075 · −0.04 |
| `__tb_h63` | `__tb`, live 63 | hold plateau | 0.70 (h0) · 0.70 · 0.78 · 3.4 · 0.077 · 0.03 | 0.51 (h0) · 0.51 · 0.54 · 2.6 · 0.075 · −0.11 |
| `__tb_h42_late` | `__tb_h42` from the 6th session | copycat test | 0.78 (h5) · 0.75 · 0.87 · 2.9 · 0.074 · 0.05 | 0.67 (h5) · 0.61 · 0.72 · 2.5 · 0.073 · −0.02 |
| `__tb_h42_rank` | `__tb_h42`, rank | shape | 0.74 (h5) · 0.62 · 0.78 · 2.6 · 0.075 · −0.05 | 0.53 (h10) · 0.31 · 0.53 · 1.6 · 0.060 · −0.23 |
| `__tb_h42_liq` | `__tb_h42` in the top ⅔ of 63-session dollar volume (t−1, held 21), `gated=True` | the lowest-liquidity tercile carried ~0 | **1.18 (h10)** · 0.80 · **1.23** · 2.6 · 0.059 · **0.60** | 0.96 (h10) · 0.59 · 0.98 · 1.2 · 0.058 · 0.42 |

## 3. What I learned

1. **The catalogue form is weak and erratic.**
   - 0.42 styled (IC t 2.2, IC about 0.001, flat out to lag 20), but only 0.16 plain.
   - By year (h0): −0.38, 2.11, 1.58, −1.34, −1.08, −1.49, 1.39, −0.01, 1.15, 1.78. Three negative years in a row in 2015-17.
   - The lowest-liquidity tercile loses (Sharpe −0.25); mid and high gain (0.59, 0.37). This is the opposite of the catalogue's prediction that it would be stronger in ranks 1,001-2,000.
2. **The main score is "skilled minus unskilled", not "follow the skilled".**
   - Its P&L correlates 0.55 with `__top`, −0.56 with `__low` and −0.03 with plain net buying (`__raw`).
   - `__top` and `__low` both correlate about +0.4 with `__raw`: each carries a common net-buying component, which the main score cancels.
   - The two tails are each informative: low-skill filers' buying predicts *under*performance (`__low` h0 −0.51, IC t −2.5), and high-skill filers' buying predicts outperformance (`__top` 0.39, IC t 2.4).
   - Taking only the tails, with opposite signs (`__tb`), lifts the result to 0.62 / 0.43 (IC t 3.3 / 2.4), with the residual after momentum and reversal at 0.70.
3. **Yet skill barely persists at the filer level.**
   - Across filers, the Spearman correlation of SKT at an epoch with the filer's *next* quarterly RT averages 0.003 (t ≈ 1). The same holds for L = 4/8/12 and for every skill form: sum/(n+4), mean, IR, rank-based.
   - Book skill (SKB) is slightly negative (−0.0065, t −1.5).
   - So the stock-level edge cannot be explained by "skilled managers' next trade portfolios win". It comes from the tails meeting in the cross-section of stocks: names that high-RT filers buy while low-RT filers sell. Whatever the extremes of trade-skill sort on (style, crowding, filer type), it is not a durable manager trait I could measure.
   - This also explains the fragility in L (point 5).
4. **Timing.**
   - A shorter live window helps up to a plateau: live 42 → 0.75, 63 → 0.70, 100 → 0.62. At 21 sessions h0 drops to 0.30; it recovers only smoothed (0.63 at h60).
   - **Not copycat pressure:** skipping the first 5 sessions after disclosure keeps or improves the result (`__late` 0.47 vs 0.42; `__tb_h42_late` 0.78 vs 0.75).
   - SNAP and ROLL give the same result (0.41 vs 0.42), with lower turnover for SNAP: the per-filer disclosure date adds nothing.
5. **Robustness problems.**
   - **L is not a plateau:** `__tb` at L = 8 / 10 / 12 gives 0.26 / 0.31 / 0.62, and IC t 0.1 / 1.6 / 3.3. L = 12 is the catalogue's pre-registered default (and the decision-12 maximum), not chosen on results, but the slope is steep.
   - **The threshold is peaked:** 0.7 / 0.8 / 0.9 give 0.32 / 0.62 / 0.43, though IC t is 2.5-3.4 at all three.
   - Robust (rank) skill is weaker (0.21).
6. **Trade sizing.**
   - The fraction of the company (τ) works best. Dollar-volume scaling (`__dv`, 0.05) and book share (`__aum`, 0.23) are weak or negative.
   - Counting skilled buyers minus sellers (`__sign`) loses most of the edge. Large trades relative to the firm carry it.
7. **Liquidity gate.**
   - Restricting `__tb_h42` to the top two-thirds by dollar volume (gated, a 21-session hold against churn) gives 1.18 / 0.96 at h10, residual 1.23, net +0.60.
   - It is chosen after seeing the size split, so it carries one extra degree of selection.
8. **Concentration:** none. `__tb_h42` has its top 1% of name-days at 20% of absolute P&L and a clipped (±30%) Sharpe of 0.75 = unclipped. The largest name-days are real takeover and squeeze moves (ARQL, PTLA, GME, ZGNX), none flagged `suspect`.

## 4. Robustness of the chosen ones (`ex`)

- **`__tb_h42`:**
  - Hold plateau 42-100 (0.62-0.75); positive at every half-life.
  - Both neutralisations positive (0.75 / 0.60; styled/plain P&L correlation 0.72).
  - By year (h0): −0.90, 2.45, 2.06, 0.27, −0.26, −0.66, 1.88, 0.98, 0.74, 1.12, so 7 of 10 positive.
  - Liquidity terciles 0.38 / 0.45 / 0.34. Long and short sides 0.28 / 0.43.
  - Weak points: L (0.26 at L = 8) and the threshold.
- **`__tb_h42_liq`:**
  - By year (h0): −0.94, 2.00, 1.53, −0.01, 1.04, −0.59, 1.27, 0.80, 1.43, 1.29.
  - Long and short sides 0.40 / 0.33.
- **The catalogue form:** see point 1. The 2015-17 losses are shared by every variant (2017 is negative in all).

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

| Expression | Styled: gross (h) · h0 · resid · IC t · TO · net | Plain: gross (h) · h0 · resid · IC t · net | By year, styled gross at h0 |
|---|---|---|---|
| `__tb_h42` (main) | **−0.72 (h5) · −0.78** · −0.72 · −2.0 · 0.078 · −1.31 | −0.83 (h5) · −0.84 · −0.92 · −2.6 · −1.23 | 2022 −0.78, 2023 −0.79 |
| `__tb_h42_liq` | 0.35 (h0) · 0.35 · 0.37 · −0.9 · 0.172 · −0.38 | 0.03 (h0) · 0.03 · −0.07 · −1.7 · −0.54 | 2022 1.09, 2023 −0.48 |
| (catalogue form) | 0.13 (h10) · −0.10 · 0.16 · 0.0 · 0.043 · −0.33 | −0.19 (h20) · −0.32 · −0.35 · −1.3 · −0.48 | 2022 −0.35, 2023 0.18 |

**OW1 does not confirm on `cf`.**
- The main expression reverses in both years, both ways, with a significantly negative IC.
- The liquidity-gated runner-up keeps a small positive styled gross, all from 2022, with a negative IC. Its `cf` turnover (0.17) is three times its `ex` turnover; I did not find why in the time available (the 21-session gate hold and h0 being the best half-life are candidates).
- The catalogue form is about zero.

## 6. Recommendation

- **Main: `r2_ow1_skill_trade_follow__tb_h42`.**
  - Score: each ACT filer's latest quarterly trades as a fraction of the company, +1 if its trade skill is in the top 20% of ACT filers and −1 if in the bottom 20%, live 42 sessions from disclosure, z-transformed.
  - `ex` 0.75 styled (h5; h0 0.74), plain 0.60, residual 0.84.
  - **`cf` −0.72.** On the evidence I would not trade it. Keep it for the model as "skilled vs unskilled disagreement", an input rather than a stand-alone alpha.
- **Runners-up:**
  - `__tb_h42_liq`: the best `ex` result (1.18 gross, net 0.60), `cf` 0.35 styled with a negative IC. The gate was chosen after seeing the size split.
  - The catalogue form: `ex` 0.42, `cf` about 0. Kept as the reference.
- **Expressions tried: 29**, all in the registry.
- **For the user to judge:**
  - whether the skilled-minus-unskilled reading is a real effect that failed in 2022-23 (a regime: all variants also lost in 2015-17), or an `ex` artefact of L = 12 and the 0.8 threshold. The flat filer-level persistence (point 3) and the L sensitivity argue for the latter;
  - `__unsk` (fade low-skill filers' buying: `ex` 0.51, IC t 2.5, not run on `cf`) as a simpler one-sided version, if the idea is kept;
  - whether to test skill on longer-lived traits (filer type from ADV, turnover, concentration) instead of trade returns, given that trade returns do not persist.

## 7. Harness gaps and data problems

- **The leak gate cannot test 13F alphas** (synthetic ids). My real-data truncation test found three genuine look-ahead paths in my first version, all through *late filings* (section 1). A shared real-data truncation check (drop filings known after date[r], perturb panel rows ≥ r, compare rows ≤ r) would catch this class for every event-table alpha. The script is `leakreal.py` in the scratch folder.
- **Simplifications against S2:**
  - Only each filer's first full report per quarter is used. Later restatements and NEW HOLDINGS amendments are ignored. This is point-in-time safe but leaves information out.
  - `npos` counts mapped positions only (the 13F table keeps only CUSIPs mapped to our securities).
- **Market cap** is missing for most names before 2011, so trades before then (skill history only) are dollar-weighted. The τ of 2012+ scores falls back to a 13F-based estimate for about 7% of names.
- **2024+ rows seen:** in my first look at the 13F table (before the coordinator's rule), I printed the first rows of the 2016-06-30 report period. They were a 2016-Q2 report by one filer *filed in January 2025*, and the summary line showed that period's latest `known` date as 2026-08-28. No holdings values or returns from 2024+ were examined, and every alpha and diagnostic reads only filings known by 2023-12-31.
- **Speed:** the 13F build (64 quarters, trades, trade returns) takes about 40 s per process and each expression about 11 s more. A two-way evaluation took about 60-90 s.
