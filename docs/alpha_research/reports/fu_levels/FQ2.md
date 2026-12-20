# FQ2 · `cbop_true`: cash-based operating profitability

*Round-2 implementation, 2026-12-18, on the rebuilt panel (2008 start, float32). Code: `src/veyra/research/alphas/r2/fu_levels.py`. 30 expressions, all registered and evaluated on `ex`. Three were also run once on `cf`.*

## 1. Mechanism

Some of the operating profit a firm reports is accruals, not cash: receivables and inventory build up while payables and deferred revenue shrink. Take those working-capital accruals out and what is left is the profit that arrived in cash. Ball, Gerakos, Linnainmaa and Nikolaev (2016) find that this cash-based operating profitability (CBOP) predicts returns better than accrual-based profit, and that it absorbs the accrual anomaly. The catalogue builds CBOP from balance-sheet changes. It asks two questions: does this beat FQ1's OP, and does it beat the old `cash_prof` (CFO + R&D)?

**Construction (catalogue, variant a):**
- OP = gross profit − SG&A (TTM). Where either is missing, OP = operating income + nz(R&D).
- d(x) = x − x[−4], the same firm four quarters earlier. It is 0 where x is not tagged at both dates. d(DRT) is also 0 across the ASC 606 date.
- CBOP = OP − d(receivables) − d(inventory) + d(payables) + d(DRT). It needs at least one working-capital item tagged at both dates.
- Score = CBOP / A_lag (assets four quarters earlier). Financials are excluded.

**Timing:**
- Every quantity is built per company and period end with `dx._fn_data` (`wide`, `lag_join`). It is dated by the latest `avail` of all its inputs, lagged periods included. `avail` is the filing date plus one calendar day.
- `lay` puts it on the panel. Row t shows the latest period whose quantity could be computed from inputs public before session t.
- Where market cap is used (`__ev`), it is the previous close's.
- The look-back is at most 8 quarters (`__chg`), well inside the 16-quarter cap.

**Leak checks:**
- `leak.check_alpha` reports every FQ2 alpha as "untestable on synthetic data": the XBRL frames are read from disk against synthetic ids. `library.run` evaluates such alphas with a warning.
- I therefore also ran the same-day, future-rows and look-back checks with the laid arrays seeded as synthetic quarterly steps through `ctx.get`. All 30 pass. This covers the panel-side code: FIN masks, gates, the delayed market cap in `__ev`, the size gate and the blend. The frame side is dated by construction.
- `tests/test_alpha_lookback_static.py` passes.

## 2. Expressions tried (`ex`, 2012-2021)

All names start with `r2_fq2_cbop_true`. Each version's cells show:
- gross Sharpe at the best-gross half-life (that half-life was 0 everywhere except where marked);
- gross Sharpe at h0;
- residual Sharpe after momentum and reversal (best-gross h);
- IC t (Newey-West);
- daily turnover at the best-net half-life;
- net Sharpe.

**Styled** (industry + beta, volatility and size) is the headline; FQ2 is not a style thesis. **Plain** is industry only. Coverage is the share of universe name-days with a score: 0.74 for the BS builds, 0.79 for the CFO builds, 0.64 for `__cfwc`. Gated alphas show 1.0.

| Suffix | What is different | Why | Styled: gross (h) · h0 · resid · IC t · TO · net | Plain: gross · h0 · resid · IC t · TO · net |
|---|---|---|---|---|
| (none) | catalogue (a): BS-built CBOP / A_lag | the catalogue's expected best | 0.73 · 0.73 · 0.72 · 7.0 · 0.028 · 0.42 | 0.18 · 0.18 · 0.36 · 5.5 · 0.025 · 0.02 |
| `__ctrl_op` | OP / A_lag, no accrual correction (FQ1's form) | the control the thesis must beat | 0.70 · 0.70 · 0.67 · 7.1 · 0.027 · 0.41 | 0.17 · 0.17 · 0.34 · 5.7 · 0.023 · 0.02 |
| `__ctrl_cfo` | (CFO + R&D) / A_lag, the old `cash_prof` | the other control the catalogue names | **1.41** · 1.41 · 1.46 · 8.5 · 0.028 · 1.14 | 0.68 · 0.68 · 0.95 · 7.1 · 0.026 · 0.51 |
| `__acc` | BS working-capital correction alone | does the accrual part carry anything? | 0.07 · 0.07 · 0.21 · **−1.8** · 0.033 · −0.38 | 0.15 · 0.15 · 0.27 · −0.9 · 0.032 · −0.26 |
| `__nodr` | (b) without the deferred-revenue term | catalogue variant | 0.51 (h60) · 0.50 · 0.57 · 5.9 · 0.022 · 0.23 | 0.09 (h60) · 0.08 · 0.28 · 5.0 · 0.020 · −0.04 |
| `__sbc` | (c) minus stock pay | stock pay is a real cost | 0.42 · 0.42 · 0.47 · 5.2 · 0.029 · 0.13 | 0.05 · 0.05 · 0.23 · 4.7 · 0.025 · −0.10 |
| `__aavg` | (d) over average assets | plateau over the denominator | 0.70 · 0.70 · 0.71 · 6.4 · 0.028 · 0.39 | 0.16 · 0.16 · 0.36 · 5.2 · 0.025 · 0.01 |
| `__ind` | (e) minus the SIC2 median | catalogue variant | 0.67 · 0.67 · 0.64 · 6.5 · 0.029 · 0.35 | 0.14 · 0.14 · 0.33 · 5.3 · 0.020 · −0.01 |
| `__z` | winsorised z instead of rank | weights the tails | 0.68 · 0.68 · 0.70 · 6.7 · 0.031 · 0.43 | 0.22 · 0.22 · 0.41 · 5.3 · 0.027 · 0.09 |
| `__ev` | CBOP / enterprise value | the price-scaled reading (quality + value) | 0.16 · 0.16 · 0.38 · 0.6 · 0.039 · −0.07 | 0.12 · 0.12 · 0.24 · 1.5 · 0.036 · −0.05 |
| `__chg` | CBOP / A_lag minus its value a year earlier | is it the level or the improvement? | −0.20 · −0.20 · −0.40 · 4.1 · 0.035 · −0.63 | −0.40 · −0.40 · −0.50 · 3.8 · 0.024 · −0.75 |
| `__fresh` | only in the 30 sessions after the filing (gated) | information age (FQC1) | 0.55 (h60) · 0.55 · 0.60 · 5.7 · 0.024 · 0.26 | 0.07 (h60) · −0.03 · 0.26 · 4.3 · 0.023 · −0.08 |
| `__vs` | main, inverse-volatility sizing | the worst name-days were short biotech jumps | 0.97 · 0.97 · 0.97 · 7.0 · 0.025 · 0.58 | 0.27 · 0.27 · 0.49 · 5.5 · 0.025 · 0.08 |
| `__cfo_same` | `__ctrl_cfo` only where the main score exists | is CFO's lead the measure or the larger sample? | 1.39 · 1.39 · 1.43 · 8.3 · 0.028 · 1.12 | 0.67 · 0.67 · 0.95 · 7.0 · 0.026 · 0.50 |
| `__cfacc` | (OP + CFO − NI) / A_lag: OP less total accruals from the cash-flow statement | read the accruals from the CF statement | 1.21 · 1.21 · 1.19 · 8.3 · 0.028 · 0.90 | 0.61 · 0.61 · 0.81 · 7.0 · 0.025 · 0.41 |
| `__cfo_sbc` | (CFO + R&D − stock pay) / A_lag | is CFO's lead its stock-pay add-back? | 1.34 · 1.34 · 1.34 · 8.5 · 0.028 · 1.04 | 0.57 · 0.57 · 0.81 · 6.9 · 0.026 · 0.40 |
| `__xres` | main without pre-revenue research firms (FQC16) | the shorts were loss-making biotechs | 0.76 · 0.76 · 0.71 · 6.7 · 0.027 · 0.44 | 0.18 · 0.18 · 0.35 · 5.1 · 0.020 · 0.01 |
| `__prof` | main among OP > 0 firms (gated) | loss-maker regime (FQC2) | 0.78 · 0.78 · 0.71 · 5.6 · 0.027 · 0.44 | 0.29 · 0.29 · 0.46 · 4.8 · 0.024 · 0.08 |
| `__small` | main in the less liquid half (gated) | catalogue: stronger among small firms | 0.63 · 0.63 · 0.59 · 5.8 · 0.042 · 0.33 | 0.29 · 0.29 · 0.40 · 5.7 · 0.037 · 0.07 |
| `__hiacc` | main in the top third of \|acc\| / A (gated) | catalogue: stronger among high-accrual firms | 0.63 · 0.63 · 0.64 · 4.8 · 0.027 · 0.35 | 0.25 · 0.25 · 0.38 · 4.8 · 0.024 · 0.09 |
| `__cfwc` | the paper's CBOP with WC accruals from the CF statement: (OP + CFO − NI − D&A − SBC) / A_lag | the paper's definition, measured where accruals are measured well | 0.93 · 0.93 · 0.91 · 7.9 · 0.028 · 0.61 | 0.44 · 0.44 · 0.63 · 6.6 · 0.025 · 0.25 |
| `__acc_cf` | CF-statement WC accruals alone, (CFO − NI − D&A − SBC) / A_lag | compare with `__acc` | 0.57 · 0.57 · 0.61 · 2.1 · 0.033 · 0.13 | 0.64 · 0.64 · 0.60 · 1.3 · 0.031 · 0.27 |
| `__acc_noacq` | `__acc` among firms with no acquisitions in the year (gated) | are BS changes contaminated by M&A? | 0.24 · 0.24 · 0.34 · −0.9 · 0.038 · −0.20 | 0.28 · 0.28 · 0.39 · −0.3 · 0.036 · −0.11 |
| `__noacq` | main among non-acquirers (gated) | same question, on CBOP | 0.54 · 0.54 · 0.51 · 6.7 · 0.033 · 0.23 | 0.12 · 0.12 · 0.28 · 5.6 · 0.029 · −0.04 |
| `__op_noacq` | OP / A_lag on the same names as `__noacq` | its control | 0.43 (h60) · 0.40 · 0.44 · 6.4 · 0.022 · 0.17 | 0.05 (h60) · 0.04 · 0.22 · 5.5 · 0.021 · −0.08 |
| `__cfo_vs` | `__ctrl_cfo`, inverse-volatility sizing | best measure × best sizing | **1.50** · 1.50 · **1.62** · 8.5 · 0.032 · 1.17 | 0.70 · 0.70 · 1.01 · 7.1 · 0.030 · 0.49 |
| `__cfwc_vs` | `__cfwc`, inverse-volatility sizing | same, for the paper's form | 1.14 · 1.14 · 1.15 · 7.9 · 0.031 · 0.73 | 0.52 · 0.52 · 0.75 · 6.6 · 0.029 · 0.28 |
| `__cfo_nord` | CFO / A_lag without the R&D add-back | plateau / what the R&D add-back does | 0.81 · 0.81 · 0.83 · 7.9 · 0.029 · 0.52 | 0.27 · 0.27 · 0.47 · 6.4 · 0.025 · 0.11 |
| `__cfo_aavg` | (CFO + R&D) / average assets | plateau over the denominator | 1.40 · 1.40 · 1.45 · 8.4 · 0.028 · 1.13 | 0.65 · 0.65 · 0.93 · 7.0 · 0.025 · 0.49 |
| `__blend` | mean rank of main and `__ctrl_cfo` | do the two builds add? | 1.21 · 1.21 · 1.20 · 8.5 · 0.028 · 0.92 | 0.44 · 0.44 · 0.67 · 6.6 · 0.025 · 0.29 |

All are slow signals. Turnover is about 3% a day. The best gross half-life is h0, but the half-life curve is flat (`__cfo_vs`: 1.50 at h0, 1.37 at h5, 1.30 at h60), so smoothing costs little gross and the net Sharpe holds.

## 3. What I learned

1. **The catalogue's build works, but only as well as plain OP.**
   - CBOP / A_lag reaches styled gross 0.73 (IC t 7.0). OP / A_lag without the correction reaches 0.70, and their P&L correlation is 0.93.
   - The balance-sheet working-capital correction alone (`__acc`) earns nothing: gross 0.07, IC t −1.8, with the wrong sign in 2020 (Sharpe −1.8).
   - The useful part of the correction is the deferred-revenue term: without it the main drops to 0.51.
   - So the thesis's prediction "stronger than FQ1" holds only by 0.03 on this build.
2. **The cash-flow statement measures cash content far better than balance-sheet changes.** This was the turning point.
   - `__ctrl_cfo` (CFO + R&D) earns 1.41, and 1.39 on exactly the main score's names (`__cfo_same`), so its lead is the measure, not the sample.
   - Taking the accruals from the CF statement instead of the balance sheet lifts the paper's own definition from 0.73 to 0.93 (`__cfwc`). OP less total CF accruals reaches 1.21 (`__cfacc`).
   - The CF-statement accruals alone (`__acc_cf`) have IC t +2.1 and gross 0.57 styled / 0.64 plain. The BS accruals have t −1.8.
   - The two accrual measures correlate only 0.42 in rank across firm-quarters.
   - This is Hribar and Collins (2002): balance-sheet changes mix in acquisitions, divestitures, FX translation and reclassifications. Our balance sheet also lacks the paper's prepaid-expense and accrued-liability lines.
3. **Acquisitions explain only a small part of the gap.**
   - Among firms with no cash acquisitions in the year (about 82% of firm-quarters), `__acc` improves from 0.07 to 0.24, but its IC t stays negative (−0.9).
   - The CBOP-over-OP gain grows from 0.03 to 0.11 (`__noacq` 0.54 vs `__op_noacq` 0.43).
   - Most of the balance-sheet noise is therefore something else: FX, tag switches between periods, items that are not tagged.
4. **The R&D add-back carries much of the CFO measure.** Without it, CFO / A_lag drops from 1.41 to 0.81 (`__cfo_nord`).
   - OP is inconsistent here: `sga` may or may not contain R&D, and the fallback adds R&D back. That may be part of why every OP-based build trails.
   - Stock pay matters little: subtracting it costs CFO + R&D only 0.07 (`__cfo_sbc`). It costs the BS build more (0.73 to 0.42).
5. **The losses come from short biotechs.**
   - The worst name-days are not bad bars (none flagged suspect): they are +130-295% days of loss-making biotechs held short (PBYI, ICPT, MGNX, SRPT, AIMT, WATT).
   - Clipped at ±30%, the main's Sharpe rises from 0.73 to 0.93.
   - Inverse-volatility sizing helps every build: main 0.73 to 0.97, `__cfwc` 0.93 to 1.14, CFO 1.41 to 1.50.
   - Dropping the pre-revenue research firms (`__xres` 0.76) or keeping only profitable firms (`__prof` 0.78) helps less than sizing.
6. **The catalogue's conditioning predictions fail.**
   - The less liquid half is not stronger (`__small` 0.63, with turnover up to 4%).
   - The high-accrual third is not stronger (`__hiacc` 0.63).
   - Fresh filings are not stronger (`__fresh` 0.55): it is a level signal with no information-age decay.
   - The IC of `__cfo_vs` is even across liquidity terciles (0.0098 / 0.0083 / 0.0113).
7. **The level carries the signal; its price or its change does not.** CBOP / EV gives 0.16 and the year-on-year change gives −0.20. The change's IC t is +4.1, but its P&L is negative. Value tilts did badly in 2012-2021.
8. **The styled version is the right headline, and the plain one is much weaker** (`__cfo_vs` 0.70, the main 0.18).
   - Under industry-only neutralisation the low and mid liquidity terciles lose money (Sharpe −0.05 / 0.19 for `__cfo_vs`, against 1.13 in the top tercile). Profitable firms are low-volatility and larger, and those exposures cost money there.
   - In the styled version every tercile earns: 1.23 / 1.04 / 0.98.
9. **Style exposures of the CFO build** (`__ctrl_cfo` summary correlations): momentum +0.38, book-to-price −0.35, leverage −0.31, growth +0.27, long-term reversal +0.27.
   - After momentum and reversal the residual is still 1.62 (momentum beta 0.22).
   - It is a quality-growth tilt, and nothing in the evaluator removes value. That matters for `cf` (section 5).
   - The BS build leans the other way: earnings yield +0.41, book-to-price −0.08.

## 4. Robustness of the chosen ones

**`__cfo_vs` (CFO + R&D over A_lag, volatility-sized):**
- Plateau:
  - unsized 1.41;
  - over average assets 1.40;
  - minus stock pay 1.34;
  - on the main's sample 1.39;
  - half-lives h0-h60 from 1.50 to 1.30.
- Both sides earn: long Sharpe 0.90, short 0.89, long share 0.61. The top 10 names carry 8% of the P&L, and clipped at ±30% the Sharpe is 1.63.
- All size terciles are positive in the styled version.
- By era (h0 gross Sharpe): 2012-14 −0.11, 2015-19 1.62, 2020-21 2.64. By year it is negative in 2012 (−1.1) and 2019 (−1.3).
- It is weak before 2015, as every FQ2 build is (the main −0.24, `__cfwc` −0.17). XBRL coverage is thinner then.

**`__cfwc_vs` (the paper's definition with CF-statement accruals):**
- Unsized 0.93, sized 1.14, half-lives 1.14 to 0.93.
- Long-led: long 0.77, short 0.31.
- Size terciles 0.70 / 0.78 / 0.66.
- By era: −0.17 / 1.06 / 1.77.
- P&L correlation 0.64 with `__cfo_vs` and 0.85 with the main.

**Main (catalogue form):**
- Plateau across denominators (0.70 / 0.73), rank vs z (0.68) and industry demeaning (0.67).
- Long-led (long 0.55, short 0.21). Size terciles 0.58 / 0.47 / 0.31.
- By era: −0.24 / 0.95 / 1.30.

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

| Expression | Styled: gross (h) · h0 · resid · IC t · net | Plain: gross · h0 · resid · IC t · net | Styled h0 gross by year |
|---|---|---|---|
| `__cfo_vs` (main) | 0.47 · 0.47 · 0.41 · 2.3 · 0.19 | 0.45 · 0.45 · 0.46 · 3.2 · 0.27 | 2022 −0.34, 2023 1.40 |
| `__cfwc_vs` | 0.78 (h20) · 0.77 · 0.74 · 3.2 · 0.50 | 0.57 · 0.57 · 0.71 · 3.5 · 0.42 | 2022 −0.08, 2023 1.81 |
| catalogue main | 0.72 · 0.72 · 0.68 · 3.1 · 0.49 | 0.58 · 0.58 · 0.78 · 3.5 · 0.47 | 2022 0.02, 2023 1.53 |

- All three keep their sign in both versions, with positive net Sharpe.
- The ranking flips:
  - the CFO build, best on `ex`, is the weakest on `cf`;
  - it loses in 2022 (−0.34), the year growth sold off and value rallied;
  - this fits its book-to-price −0.35 and growth +0.27 tilt and its reliance on the R&D add-back (section 3, points 4 and 9).
- The catalogue's BS build and the paper's CF-statement build hold up better (0.72 and 0.78). They tilt less against value.
- Two years is short; read it as a warning about the CFO build's style exposure, not as a verdict.

## 6. Recommendation

- **Main: `r2_fq2_cbop_true__cfo_vs`.**
  - Score: (CFO + R&D) / assets a year earlier, ex-financials, sized by inverse volatility, styled.
  - `ex`: gross 1.50 at h0 (plain 0.70), residual after momentum and reversal 1.62, IC t 8.5, net 1.17.
  - `cf`: gross 0.47, plain 0.45.
  - It is the best measure of cash-based operating profitability on `ex` by a wide margin, robust across denominators, sizes, sides and half-lives.
  - Its name says "ctrl" because it began as the catalogue's comparison with the old `cash_prof`. It is that measure on the new panel and timing, with volatility sizing.
- **Runners-up:**
  - **`r2_fq2_cbop_true__cfwc_vs`:** the paper's own definition, OP less working-capital accruals, with the accruals read from the cash-flow statement. `ex` 1.14 / plain 0.52, `cf` 0.78. Less anti-value than the main, P&L correlation 0.64 with it. If the user weighs `cf` and style neutrality more than `ex`, this is the pick.
  - **`r2_fq2_cbop_true`:** the catalogue's balance-sheet build. `ex` 0.73 / plain 0.18, `cf` 0.72. It is no better than plain OP on `ex`. Kept as the reference and for its earnings-yield-leaning style mix.
- **Expressions tried:** 30, all kept in the registry.
- **For the user to judge:**
  - **The main's style tilt.** Book-to-price −0.35 and growth +0.27, and the evaluator's residual removes only momentum and reversal. A value-factor residual would show how much of its 1.50 is anti-value. The `cf` reversal in 2022 suggests a real part.
  - **Whether to keep the BS build.** Its accrual piece is noise (point 2), and the deferred-revenue term is its only useful component. That term may deserve its own test as a fu_changes idea; it was not tested alone here.
  - **The accrual component as a separate input.** `__acc_cf` (CF-statement working-capital accruals) earns 0.57 / 0.64 with P&L correlation near 0 to every profitability build. It may help a combination more than any FQ2 level does.
  - **Levers on net:** the signals trade about 3% a day at h0; smoothing to h20-h60 keeps nearly all the gross.

## 7. Harness gaps or data problems

- **The leak gate cannot test fundamental-frame alphas.** `leak.check_alpha` runs them against synthetic ids, so every FQ2 alpha is "untestable" and evaluated with a warning. I ran my own seeded checks (laid arrays as synthetic quarterly steps through `ctx.get` keys `r2fq2_lay_*`), and all pass.
  - Suggestion: let `disk_inputs` seed the `r2fq2_*` keys, or give `synthetic()` a small XBRL frame, so the gate covers these alphas itself.
- **No value residual.** The momentum and reversal residual cannot show how much of a quality signal is anti-value. A book-to-price factor book next to momentum and reversal would answer the main open question here.
- **The P&L file has every half-life only for the headline version.** For the plain version it has only the best half-life, so my era analysis is styled only.
- **Extended items (`payables`, deferred revenue, `dna`, `acquisitions`) are not on `Ctx.fund`.**
  - I built one per-period frame (`_fq2_frame`, process-memoised) and laid each quantity. That was fast enough: each version evaluated in 11-18 s, and a 13-alpha batch took about 7 minutes including setup.
  - The `dx_fn` disk cache was not used: its key covers only the dx modules' code.
- **Data:** no prepaid-expense or accrued-liability items, so the BS build has 4 of the paper's 6 working-capital lines. Whether `sga` includes R&D is unknown (card open question); it likely weakens every OP-based build.

## Point-in-time fix (2026-12-19)

**What was wrong.** Each quantity was dated by the latest `avail` of every input, lagged ones included. An input first published later (a TTM line or year-ago value first tagged in a later filing) moved the row later in the full data, while a real-time build showed it at the quarter's 10-Q. Before the fix 15 of the 16 quantities failed the decision-15 truncation check at 5 cutoffs (0.06-5.8% of rows, almost all rows shown earlier in real time; `acq_al` also had rows only the full data showed).

**The fix** (decision 15, `_first_known`):
- Each quantity is dated at the first `avail` of its own period's inputs at which it can be computed from inputs public by then, and keeps the value computed then.
- Fallbacks (gross profit - SG&A else operating income + R&D, the deferred-revenue tags, stock pay), working-capital lags and assets a year earlier count only if public by then. DRT and CBOP / A_lag are fixed when first known, and their lagged values are those.
- Definitions, names and the main are unchanged. About 6% of rows of the CBOP quantities are now dated earlier (with the inputs known then); 17-43 rows per quantity whose lag came only after the quarter's own inputs are now missing (990 for `acq_al`, mostly period ends without assets).

Real-data truncation check (frames rebuilt from fundamentals rows with `avail` before each cutoff, compared with the full build on what the panel sees before it; 33 cutoffs 2010-2023): 0 differences after the fix. Scripts: scratch `fixes/trunc.py`.

**Re-run:** pending, on `ex` after the panel rebuild (coordinator; list in scratch `fixes/fq_rerun.md`). The `cf` result above predates the fix.
