# FQ4 · `sbc_burden`: stock pay as a share of gross profit

*Round-2 implementation, 2026-12-18, on the rebuilt panel (2008 start, float32). Code: `src/veyra/research/alphas/r2/fu_levels.py` (FQ4 section, after FQ2). 25 expressions, all registered and evaluated on `ex`. Three were also run once on `cf`.*

## 1. Mechanism

Stock pay is a real cost, paid in dilution. Non-GAAP earnings leave it out, and operating cash flow adds it back. The thesis: investors who follow those numbers over-price firms that hand a large share of their gross profit to employees in stock, so a high burden should predict low returns.

The catalogue presents it as a test of the old `dx_sbc_adjusted_quality` result: did that result come from the stock-pay term or from the profitability term?

**Construction (catalogue):**
- SBC = `sbc_ttm` (the cash-flow add-back), else `sbc_expense_ttm` (from the note), else 0 where `cfo_ttm` is present.
- B = SBC / GP for GP > 0. Where gross profit is missing, the denominator is 0.4 × `revenue_ttm`. B is missing where GP ≤ 0.
- Score = −B, clipped at −2. Financials (SIC 60-67) are excluded.

**Timing and leak checks:**
- Every quantity is built per company and period end (`dx._fn_data.wide`, `lag_join`). It is dated by the latest `avail` (filing + 1 day) of all its inputs, lagged periods included, and laid on the panel with `lay`. Where SBC is filled with 0, it is dated by CFO.
- Market cap is the previous close's. 12-1 momentum reads sessions t−252 to t−22. The earnings-release age (`earnings_ann`) counts a release from the session it is usable, under the 15:30 rule.
- The look-back is at most 4 quarters (`__chg`, and sales growth in `__style`).
- `leak.check_alpha` reports every FQ4 alpha as "untestable on synthetic data", like FQ2's. I re-ran the same-day, future-rows and look-back checks with the alphas' `ctx.get` keys seeded:
  - `r2fq4_lay_<q>` for every laid quantity: random quarterly steps; for `b_adj`, uniform on 0-2 so that `__flip` varies;
  - `r2fq4_age_b_gp`, a 63-session sawtooth;
  - `r2fq4_rel_age`, a sawtooth that differs across names.
- All 25 pass. `__tech` needed the synthetic panel's `sic2` redrawn from tech codes, because the synthetic SICs are 20-24 and the gate was empty.
- `tests/test_alpha_lookback_static.py` and `tests/test_alpha_map.py` pass.
- Coordinator's NaN rule: no FQ4 score writes 0 on an empty day. Gated alphas are NaN outside their subset, and the evaluator fills the neutral score.

## 2. Expressions tried (`ex`, 2012-2021)

All names start with `r2_fq4_sbc_burden`. Each version's cell shows:
- gross Sharpe at the best-gross half-life (h0 unless marked);
- gross Sharpe at h0;
- residual Sharpe after momentum and reversal (best-gross half-life);
- IC t (Newey-West);
- turnover;
- net Sharpe.

**Styled** (industry + beta, volatility and size) is the headline. **Plain** is industry only. Coverage is the share of universe name-days with a score; gated alphas show 1.0.

**Every row has the catalogue's sign** (high burden = expected to underperform). A negative Sharpe means firms with a high burden outperformed.

**For a negative result the "best-gross" half-life is the least negative one, so the h0 column is the better read of its size.**

| Suffix | What is different | Why | Styled | Plain | Cov. |
|---|---|---|---|---|---|
| (none) | catalogue (a): −SBC / GP | catalogue's expected best | −0.41 · −0.41 · −0.26 · −1.2 · 0.029 · −0.59 | −0.25 (h40) · −0.27 · −0.12 · 0.4 · 0.019 · −0.36 | 0.75 |
| `__rev` | (b) −SBC / revenue | margin-free denominator | −0.40 · −0.40 · −0.23 · −1.3 · 0.023 · −0.55 | −0.23 (h40) · −0.24 · −0.12 · 0.0 · 0.019 · −0.33 | 0.75 |
| `__mcap` | (c) dilution yield −SBC / market cap | the cost per dollar of equity; price-scaled | −0.52 (h40) · −0.67 · −0.60 · 1.4 · 0.022 · −0.78 | −0.33 (h40) · −0.43 · −0.25 · 2.5 · 0.020 · −0.46 | 0.78 |
| `__cfo` | (d) −SBC / CFO, CFO > 0 | the share of cash flow that is the add-back | −0.38 · −0.38 · −0.26 · −1.2 · 0.031 · −0.59 | −0.25 · −0.25 · −0.13 · 0.5 · 0.024 · −0.41 | 0.73 |
| `__ind` | (e) main minus its SIC2 median | catalogue: "doubt it if it vanishes within industries" | −0.37 · −0.37 · −0.21 · −1.2 · 0.023 · −0.53 | −0.24 (h40) · −0.26 · −0.10 · 0.6 · 0.019 · −0.35 | 0.73 |
| `__tagged` | main only where SBC is tagged (no zero fill) | is the zero fill noise? | −0.39 · −0.39 · −0.22 · −1.0 · 0.023 · −0.55 | −0.25 (h5) · −0.26 · −0.11 · 0.6 · 0.020 · −0.36 | 0.72 |
| `__adj` | −SBC / (OI + SBC), "adjusted" OI > 0 | the share of non-GAAP profit that is stock pay | −0.73 · −0.73 · −0.70 · −0.9 · 0.022 · −0.93 | −0.51 (h40) · −0.57 · −0.39 · 0.8 · 0.019 · −0.65 | 0.65 |
| `__chg` | −(B − B a year earlier) | rising stock pay | −0.54 · −0.54 · −0.56 · −0.8 · 0.024 · −0.97 | −0.59 · −0.59 · −0.59 · −0.3 · 0.023 · −0.95 | 0.74 |
| `__resid` | rank(−B) residualised on ranks of GP/A, CFO/A | burden net of profitability | −0.54 · −0.54 · −0.39 · −2.1 · 0.025 · −0.71 | −0.36 (h10) · −0.37 · −0.26 · −0.6 · 0.020 · −0.48 | 0.59 |
| `__vs` | main, inverse-volatility sizing | helped every FQ2 build | −0.48 · −0.48 · −0.34 · −1.2 · 0.029 · −0.69 | −0.32 (h40) · −0.32 · −0.18 · 0.4 · 0.024 · −0.45 | 0.75 |
| `__tech` | main within SIC 28, 35, 36, 38, 73 (gated) | catalogue: stronger in tech and health care | −0.35 · −0.35 · −0.20 · −1.1 · 0.028 · −0.47 | −0.19 · −0.19 · −0.06 · 0.7 · 0.022 · −0.26 | 1.00 |
| `__fresh` | main in the 30 sessions after the filing (gated) | information age (FQC1) | −0.22 · −0.22 · −0.07 · −2.2 · 0.034 · −0.64 | −0.27 (h5) · −0.32 · −0.14 · −1.2 · 0.024 · −0.42 | 1.00 |
| `__style` | rank(−B) residualised on ranks of B/P, S/P, E/P, sales growth, 12-1 momentum | the main is a value tilt (eyield +0.57, momentum −0.48) | −0.72 (h40) · **−0.88** · −0.62 · −2.0 · 0.021 · −1.04 | −0.46 (h40) · −0.62 · −0.33 · 0.7 · 0.019 · −0.66 | 0.74 |
| `__mcap_style` | `__mcap` residualised the same way | the same for the dilution yield | −0.68 (h40) · −0.88 · −0.68 · −1.0 · 0.021 · −0.98 | −0.44 (h40) · −0.59 · −0.37 · 1.3 · 0.020 · −0.63 | 0.74 |
| `__xres` | main without pre-revenue research firms | the worst name-days were biotech jumps held short | −0.54 · −0.54 · −0.40 · −2.0 · 0.028 · −0.73 | −0.33 (h60) · −0.35 · −0.21 · −0.5 · 0.019 · −0.45 | 0.72 |
| `__mcap_xres` | `__mcap` without research firms | same | −0.75 (h40) · −0.88 · −0.83 · 1.0 · 0.021 · −1.03 | −0.41 (h40) · −0.49 · −0.35 · 2.1 · 0.019 · −0.55 | 0.74 |
| `__prof` | main among OI > 0 firms (gated) | earnings-priced firms, where non-GAAP matters | −0.80 · −0.80 · −0.75 · −2.7 · 0.023 · −1.02 | −0.56 (h60) · −0.58 · −0.52 · −1.4 · 0.017 · −0.72 | 1.00 |
| `__small` | main in the less liquid half (gated) | styled low tercile was the only positive one | −0.13 · −0.13 · 0.04 · 0.0 · 0.041 · −0.33 | −0.08 · −0.08 · 0.04 · 1.0 · 0.033 · −0.23 | 1.00 |
| `__ewin` | main only 50-70 sessions after the last release (gated) | the next release, when GAAP EPS shows the stock pay | 0.12 · 0.12 · 0.23 · −0.8 · 0.235 · −0.57 | 0.11 · 0.11 · 0.16 · 0.2 · 0.026 · −0.46 | 1.00 |
| `__rd_style` | `__style` + R&D intensity, GP/A, CFO/A as regressors | stock pay or the intangible investment it comes with? | −0.68 (h10) · −0.74 · −0.58 · −2.6 · 0.020 · −0.98 | −0.50 (h40) · −0.64 · −0.38 · −0.0 · 0.019 · −0.72 | 0.58 |
| `__flip` | −1 where SBC turns an operating loss into an "adjusted" profit, else 0 | the cleanest non-GAAP illusion | −0.59 · −0.59 · −0.51 · −0.9 · 0.032 · −0.80 | −0.45 (h60) · −0.46 · −0.36 · 2.6 · 0.022 · −0.57 | 0.75 |
| `__glam` | main among the most expensive third by S/P (gated) | over-pricing should sit in glamour stocks (FQC6) | −0.08 · −0.08 · 0.07 · 1.2 · 0.031 · −0.30 | −0.15 · −0.15 · 0.02 · 1.9 · 0.028 · −0.26 | 1.00 |
| `__big` | main in the more liquid half (gated) | complement of `__small` | −0.62 (h40) · −0.64 · −0.48 · −2.2 · 0.022 · −0.77 | −0.36 (h60) · −0.41 · −0.24 · −0.4 · 0.018 · −0.46 | 1.00 |
| `__ewin_style` | `__style` in the release window (gated) | the window with the valuation and growth tilt removed | **0.29** · 0.29 · 0.31 · −0.6 · 0.230 · −0.46 | 0.36 · 0.36 · 0.35 · 0.8 · 0.394 · −0.31 | 1.00 |
| `__xwin_style` | `__style` outside that window (gated) | does the reverse premium accrue between releases? | −0.51 (h5) · −0.59 · −0.38 · −1.3 · 0.025 · −0.93 | −0.38 (h10) · −0.55 · −0.23 · 0.3 · 0.020 · −0.62 | 1.00 |

## 3. What I learned

1. **On 2012-2021 the thesis is reversed, on every reading.**
   - 23 of 25 expressions lose money with the catalogue's sign, in both neutralisations: firms with a high stock-pay burden outperformed.
   - It holds whatever the denominator (GP, revenue, CFO, market cap, adjusted OI), within industries (`__ind` −0.37), with or without the zero fill (`__tagged` −0.39), and in tech and health care (`__tech` −0.35).
   - The catalogue's "doubt it if it vanishes within industries" test is passed, but with the wrong sign.
2. **The catalogue's own formula is a value tilt, and that first looked like the explanation.**
   - Its correlations: earnings yield +0.57, book-to-price +0.46, leverage +0.53, momentum −0.48, growth −0.42, residual volatility −0.44.
   - Its P&L by year follows value: +1.7 in 2016 and +1.3 in 2021 (value rallies), and −1.3 to −1.8 in 2017-2020.
   - Its P&L correlation with FQ2's `__cfo_vs` (CFO + R&D, which includes the stock-pay add-back) is −0.41.
3. **Removing the style made the reversal stronger, not weaker.**
   - `__style` residualises the burden each session on the ranks of B/P, S/P, E/P, sales growth and 12-1 momentum. It loses −0.88 at h0, against −0.41 for the main.
   - It is negative in all three eras (12-14 −1.09, 15-19 −0.82, 20-21 −0.86) and in 8 of 10 years. The half-lives h0-h60 run from −0.88 to −0.72.
   - Adding R&D intensity and profitability as regressors (`__rd_style`) still leaves −0.74 (IC t −2.6).
   - So among firms of the same valuation, growth, trend, R&D intensity and profitability, the ones that pay more in stock did better. This fits the organisation-capital / human-capital reading (Eisfeldt and Papanikolaou 2013, from memory): stock pay marks firms whose value rests on key employees, and they earned a premium. It does not fit over-pricing.
4. **The reversal is strongest exactly where the thesis says over-pricing should be largest.**
   - Among GAAP-profitable firms, `__prof` gives −0.80 (IC t −2.7).
   - Among firms whose adjusted profit exists only because of the add-back, `__flip` gives −0.59.
   - In the share of adjusted operating income that is stock pay, `__adj` gives −0.73.
   - The large, liquid half is where non-GAAP reporting dominates. `__big` gives −0.64, and the styled top liquidity tercile is −0.81 for the main and −1.29 for `__style`.
   - The less liquid half is flat (`__small` −0.13), and so is the expensive third (`__glam` −0.08).
5. **The money is on the short side.** With the catalogue's sign, the losses come from the high-burden names held short (`__rd_style`: long leg +0.16, short leg −1.12). They are not a few names:
   - the top 10 names carry under 20% in either direction;
   - clipping returns at ±30% barely changes the result;
   - no flagged bad bars;
   - the largest name-days are genuine jumps (STRP 2017, GME 2021, PVAC 2020, MGNX 2020).
6. **Timing: a hint that the thesis acts at the next release.**
   - Restricted to the weeks around the expected next earnings release (50-70 sessions after the last one), the style-residual burden turns positive (`__ewin_style` +0.29 styled / +0.36 plain). It is positive in all three eras (0.06 / 0.15 / 0.82).
   - Outside that window the same score is −0.59 (`__xwin_style`).
   - That fits a story where the high-burden premium accrues between releases and is partly given back when GAAP EPS shows the dilution.
   - But its IC over the gated names is t −0.2, the window turns the book over at 23-39% a day (net −0.46), and the plain `__ewin` with the style tilt left in is only +0.12. Treat it as a lead, not a finding.
7. **The dilution yield (`__mcap`) ranks right but trades wrong.**
   - Its IC t is +1.4 styled and +2.5 plain (plain IC positive in every liquidity tercile), yet its P&L is −0.67.
   - Its extremes (very high stock pay against a small market cap: biotechs, small growth firms) lose, while the bulk of the ranking is slightly right.
   - Dropping research firms (`__mcap_xres`) keeps the IC at +1.0/+2.1 but does not fix the P&L (−0.88). I did not chase this further.
8. **Answer to the catalogue's question about `dx_sbc_adjusted_quality`:** the profitability term carried that result, not the stock-pay term.
   - The burden alone has the opposite sign.
   - FQ2 found the same from the other side: subtracting stock pay from CFO + R&D cost 0.07 of Sharpe (`r2_fq2_cbop_true__cfo_sbc` 1.34 against 1.41).

## 4. Robustness of the chosen ones

**`__style` (the reverse premium, read as −1×):**
- Plateau:
  - over the half-lives (−0.88 to −0.72);
  - over measures (`__mcap_style` −0.88, `__rd_style` −0.74);
  - over conditioning (`__prof` −0.80, `__big` −0.64).
- Both neutralisations: −0.88 styled, −0.62 plain.
- Every era negative (above).
- Size: the styled liquidity terciles are −0.04 / −0.35 / −1.29, so the effect is concentrated in the most liquid third. Plain: −0.72 / −0.46 / +0.23.
- Sides: high-burden names (held short) carry it. Long side −0.43, short side −0.80.
- Remaining style correlations after the residualisation (evaluator's factors): leverage +0.36, dividend yield +0.30, book-to-price +0.25, momentum −0.22. The ranks of my regressors do not remove all of the evaluator's value exposure.

**`__ewin_style`:**
- Positive in all three eras.
- P&L correlation 0.29 with `__style` and 0.12 with `__xwin_style`.
- Weak IC (t −0.2), high turnover.

**Catalogue main:** the reference. A value tilt, negative on `ex`.

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

| Expression | Styled: gross (h) · h0 · resid · IC t · TO · net | Plain: gross (h) · h0 · resid · IC t · TO · net | h0 gross by year (styled; plain) |
|---|---|---|---|
| `__style` | −0.16 (h2) · −0.17 · −0.07 · −0.0 · 0.025 · −0.50 | 0.16 (h40) · 0.13 · 0.23 · 1.6 · 0.022 · −0.01 | 2022 0.14, 2023 −0.51; 0.43, −0.19 |
| `__ewin_style` | 0.67 (h5) · 0.40 · 0.75 · 0.8 · 0.128 · 0.15 | 1.21 (h5) · 1.09 · 1.33 · 1.8 · 0.125 · 0.77 | 2022 0.89, 2023 −0.21; 1.32, 0.79 |
| catalogue main | 0.39 (h5) · 0.37 · 0.37 · 1.3 · 0.026 · 0.25 | 0.37 (h5) · 0.36 · 0.50 · 2.1 · 0.024 · 0.30 | 2022 0.81, 2023 −0.23; 0.86, −0.58 |

- **The reverse premium of `ex` mostly faded.** `__style` is near zero: −0.17 styled, which as a reverse signal is +0.17, and +0.13 plain.
- **The catalogue main turned positive (+0.37).** All of it came in 2022, the year value rallied (+0.81, then −0.23 in 2023). On `cf` its correlations are book-to-price +0.62 and earnings yield +0.64. That is the value tilt of point 2, not the thesis.
- **`__ewin_style` held up best:** +0.40 at h0 and +0.67 at h5 styled; +1.09 and +1.21 plain, positive in both years plain. It is the only expression whose `ex` and `cf` agree in sign with the thesis. Two years and a weak IC, though.

## 6. Recommendation

- **Main: `r2_fq4_sbc_burden__style`, read with the reverse sign.**
  - `ex` styled gross −0.88 at h0 (best-gross −0.72 at h40), plain −0.62; residual after momentum and reversal −0.62 (h0 −0.74); IC t −2.0.
  - That is: firms that pay more in stock than comparable firms (same valuation, growth and trend) outperformed by a Sharpe of about 0.9 over 2012-2021, in every era.
  - `cf`: −0.17 / +0.13 plain. The reversal largely faded in 2022-2023.
  - It is the clearest reading of the thesis. The thesis fails, and its mirror is a premium that may be an organisation-capital or human-capital effect, or a 2010s growth-regime effect the style ranks do not fully capture.
- **Runners-up:**
  - **`r2_fq4_sbc_burden__ewin_style`** (the thesis's sign, only in the weeks around the next release):
    - `ex` +0.29 / plain +0.36;
    - `cf` +0.40 at h0, +0.67 at h5; plain +1.09 / +1.21;
    - the one expression where the over-pricing story shows up, on both windows;
    - IC weak, turnover 13-39% a day.
  - **`r2_fq4_sbc_burden`** (the catalogue's formula):
    - `ex` −0.41 / plain −0.27; `cf` +0.37;
    - a value tilt; kept as the reference.
- **Expressions tried:** 25, all kept in the registry.
- **For the user to judge:**
  - **Whether to use the reverse sign.** The evaluator records the catalogue's sign, so the `ex` Sharpes are negative. A sign-flipped twin is a one-line alpha if the combiner needs a positive sign; I did not register one, since its P&L is the exact negative.
  - **Whether the high-burden premium is a style the evaluator does not remove.** It is strongest in the most liquid tercile (mega-cap tech: TSLA, AMZN and NFLX are among the top contributors, though no 10 names carry more than 20%), and it faded on `cf`. A growth/intangibles factor book in the residual would answer this.
  - **The release-window timing (`__ewin_style`).** It is worth a proper event study: returns of high- and low-burden firms in the days around the release, against the days between.

## 7. Harness gaps or data problems

- **The leak gate cannot test fundamental-frame alphas** (as in FQ2). Every FQ4 alpha is "untestable" and is evaluated with a warning. My seeded checks cover them (section 1). The `__tech` gate also needs a synthetic panel whose SICs include the gated codes.
- **No value or growth residual.** The momentum and reversal residual cannot show how much of a fundamental signal is value. Here the sign of the conclusion depended on it: the raw main looked like a value tilt until the style residual showed the reverse premium is not one. A B/P or earnings-yield factor book in `mr_*` would make this routine.
- **The IC and the P&L disagree in sign for the dilution yield** (`__mcap`: IC t +1.4/+2.5, P&L −0.67/−0.43). This is not a bug as far as I can tell: the IC ranks every name equally, and the book is driven by the extremes. It is worth remembering when reading IC t alone.
- **Release-window gating churns the book.** The gated window adds about 20% daily turnover. `ops.gate(..., hold=k)` does not help, because the subset itself rotates. A window score that fades in and out (a smooth weight in place of a hard gate) would need the score to carry the weight. That is possible inside the alpha, but I did not try it.
- **Data:** `sbc_ttm` covers about 75-79% of firm-quarters and `sbc_expense_ttm` adds a little. The rest are zero-filled where CFO exists, as the catalogue says. `__tagged` shows the zero fill makes no difference.

## Point-in-time fix (2026-12-19)

**What was wrong.** As FQ2 (same timing): quantities dated by the latest `avail` of their inputs, so a stock-pay, gross-profit or revenue value first published later moved a row later. 7 of 13 quantities failed the truncation check (0.1-5.5% of rows).

**The fix** (decision 15, FQ2's `_first_known`): each quantity at the first `avail` of its own inputs at which it can be computed; later inputs do not count. The burden is fixed when first known (SBC from the tag, the note or 0 with CFO; GP, else 0.4 x revenue, as known then), and `b_chg` compares with the lagged burden as known then. `b_gp_tag` keeps `b_gp` where SBC was tagged by its date (3,320 of 120,149 rows lose it: SBC was first tagged after the burden was known). `eq`, `rev`, `ni`, `gp_a`, `cfo_a` are unchanged. Definitions and names unchanged.

Real-data truncation check (frames rebuilt from fundamentals rows with `avail` before each cutoff, compared with the full build on what the panel sees before it; 33 cutoffs 2010-2023): 0 differences after the fix. Scripts: scratch `fixes/trunc.py`.

**Re-run:** pending, on `ex` after the panel rebuild (coordinator; list in scratch `fixes/fq_rerun.md`). The `cf` result above predates the fix.
