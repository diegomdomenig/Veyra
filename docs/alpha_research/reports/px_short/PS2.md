# PS2 · `rev_three_leg`: overnight, open-to-VWAP and VWAP-to-close legs

*Round-2 implementation, 2026-12-18, on the rebuilt panel (2026-12-17/18). Code: `src/veyra/research/alphas/r2/px_short.py`, section PS2 at the end of the module (two batches). It reuses PS3's `_ind_rel` / `_clean` / `x_prev` / `xid_prev` / `xon_prev` / `xon_now` / `cvx_prev` / `sig` / `_half` / `_div`, and PS14's `ps14_zk`, and changes none of them: the diff is insertions only (CRLF kept). All 32 registered expressions are evaluated on `ex` (2012-2021); three were run once on `cf` (2022-2023).*

*Leak checks.*
- Every expression passes `leak.check_alpha` (same day, future rows, 4-year look-back).
- PS2 reads only the panel and the 15:30 snapshot, both of which the synthetic panel provides, so the stock check is not vacuous.
- The check has power here. Two deliberately leaky versions fail the same-day test at once: the c leg of day t from the full-day close and VWAP of t, and the b leg of t from the full-day VWAP of t. Script: `C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/scale/PS2/power.py`.
- `tests/test_alpha_lookback_static.py` passes. The longest look-back is about 70 sessions (σ over 63 before a 5-day kernel), so no exemption is needed.

## 1. Mechanism

A day's return has three legs, and the thesis is that they mix news and pressure differently:
- **a, overnight** (close → open): mostly news. It did not revert in the old library (`rev_on_5d`, −0.16).
- **b, open → VWAP**: never tested alone. The catalogue expects it between the other two.
- **c, VWAP → close**: end-of-day pressure. It reverted strongly in the old library (`rev_close_vwap`, 1.28).

The catalogue's predictions:
- c is the strongest leg;
- b is positive at about half of c's size, and stronger in the bottom half;
- a is near zero or slightly continuing;
- **doubt the thesis if −b has no information once −c is controlled for.**

**Construction (catalogue notation).**
- The legs of day s, each industry-relative (PS3's `_ind_rel`):
  - a = x_on/σ_on;
  - b = ovx/σ_id, with ov = ln(vwap/open);
  - c = cvx/σ_id, with cv = ln(close/vwap). So ov + cv = r_id.
- Each leg is clipped at ±6. σ_leg(s) is the std of that leg's x over s−63 … s−1 (at least 40).
- Score = Σ_{j<k} 2^(−j/2)·[λ·a − b − 2c](d−j), with k = 3 and λ = +0.5 for the catalogue main.
- The newest day is required. An older missing day counts 0, and at least k−1 days must be valid.
- The single legs (`__leg_*`) are scored as reversals (−leg), so a negative Sharpe for `a` would mean the overnight leg continues.

**Timing.** The harness fills row t at the close of t and earns close t → close t+1.

| Reading | Legs used | Decision | First return earned | What is skipped |
|---|---|---|---|---|
| Close panel (no `1530`): d = t−1 | full bars t−1, t−2, … (close, full-day VWAP and open of each) | 15:30 of t, filled at the close of t | close t → close t+1 | all of day t, one session after the newest c leg |
| 15:30 panel (`__1530*`): d = t | a(t) = x_on(t) (open of t); b(t) = ln(vwap_1530/open); c(t) = ln(last_1530/vwap_1530) (minute-bar snapshot, 09:30-15:30); then full bars t−1, t−2, … | same | same | the 15:30 → close sliver and closing auction of t |
| Old `rev_close_vwap` (A8, 1.28) | the close and full-day VWAP of **t** | filled at the **same close** of t | close t → close t+1 | nothing: it traded on the close it read |

**How the old number was timed.** Its tear sheet (`reports/alphas/rev_close_vwap.md`) reads "traded at the same close", on 2012-2019 and the old top 1,000. Its daily-bar VWAP then included after-hours trades. So, like PA32's `rx_stat_coint`, it traded on the close it read: the score can't be computed until the close it is filled at. Under decision 1 it can only run in one of two ways:
- a session later, as `__cv_d1_ctrl`: 0.77 at h0;
- at 15:30, as `__cv1530_ctrl`: 0.28 at h0.

`rev_id_5d` also read the close of t; its 15:30 form is `__id5_1530_ctrl`. `rev_on_5d` uses only opens, so it was timed correctly and runs unchanged as `__on5_ctrl`. The leak gate holds back the two originals (they read the close of t), so the retimed controls stand in for them.

**VWAP source.** The catalogue asks for tick-VWAP and fallback names to be reported separately. After the rebuild, 97.9% of member-days on `ex` have a tick-summary VWAP (top half 99.3%, bottom half 96.6%; `diag2.py`). `data_readiness.md` still marks `vwap` as partial, which is out of date. With about 40 fallback names a day, a separate fallback result is not estimable, so the results are effectively tick-VWAP results. For ranks 1,001-2,000, `vwap_1530` is the minute-bar hlc3 approximation (intraday card).

## 2. Expressions tried (`ex`, 2012-2021)

Names start with `r2_ps2_rev_three_leg`. Each cell shows, in order:
- gross Sharpe at the best-gross half-life (h);
- gross Sharpe at h0, the headline;
- residual Sharpe after momentum and reversal, best-gross / h0;
- mean rank IC in % (Newey-West t);
- daily turnover at the best-gross half-life (styled);
- net Sharpe at the best-net half-life.

**Styled** (industry + beta, volatility and size) is the headline; **plain** is industry only. All use the rank transform and rank sizing. The three run on `cf` are in bold. "β rev" is the styled book's loading on the 5-day reversal factor book (`mr_beta_rev`, at the best-gross half-life).

**Batch 1 (planned before any result): the catalogue grid one step at a time around the main, the three legs, and b by size half, on both panels.**

| Suffix | What is different | Why | Styled | Plain | β rev |
|---|---|---|---|---|---|
| **`(main)`** | close panel, k = 3, λ = +0.5 | catalogue main | 1.13 (h2) · 0.97 · 0.87 / 0.56 · 0.01 (0.1) · 0.45 · −0.03 | 0.77 (h5) · 0.48 · 0.41 / 0.07 · −0.04 (−0.3) · 0.04 | 0.66 |
| `__k1` | k = 1 | catalogue variant | 1.07 (h5) · 0.59 · 0.74 / 0.14 · −0.08 (−0.7) · 0.52 · −0.31 | 0.72 (h5) · 0.29 · 0.33 / −0.02 · −0.07 (−0.5) · −0.08 | 0.70 |
| `__k5` | k = 5 | catalogue variant | 1.13 (h2) · 0.98 · 0.85 / 0.56 · −0.00 (−0.0) · 0.37 · 0.05 | 0.78 (h2) · 0.57 · 0.42 / 0.12 · −0.03 (−0.2) · 0.09 | 0.64 |
| `__lneg` | λ = −0.5 | catalogue variant | 1.01 (h2) · 0.94 · 0.95 / 0.53 · 0.12 (0.8) · 0.47 · −0.00 | 0.83 (h2) · 0.68 · 0.67 / 0.26 · 0.23 (1.2) · 0.02 | 0.92 |
| `__l0` | λ = 0 | catalogue variant | 1.09 (h2) · 0.98 · 0.99 / 0.58 · 0.07 (0.5) · 0.46 · 0.02 | 0.83 (h2) · 0.62 · 0.56 / 0.18 · 0.10 (0.6) · 0.05 | 0.83 |
| `__leg_a` | −a alone (k = 3) | single leg | 0.27 (h0) · 0.27 · −0.04 / −0.04 · 0.13 (1.3) · 0.77 · −0.58 | 0.47 (h0) · 0.47 · 0.20 / 0.20 · 0.34 (2.2) · −0.45 | 0.24 |
| `__leg_b` | −b alone | single leg (the new one) | 0.80 (h2) · 0.68 · 0.18 / 0.04 · −0.01 (−0.1) · 0.45 · −0.13 | 0.57 (h2) · 0.40 · −0.12 / −0.18 · 0.02 (0.1) · −0.06 | 0.83 |
| **`__leg_c`** | −c alone | single leg | 1.35 (h2) · **1.17** · 1.21 / 0.89 · 0.08 (0.7) · 0.45 · −0.08 | 1.09 (h2) · 0.76 · 0.92 / 0.48 · 0.11 (0.7) · 0.02 | 0.51 |
| `__leg_b_top` | −b, more liquid half (gated) | halves | 0.93 (h5) · 0.70 · 0.53 / 0.15 · 0.07 (0.7) · 0.31 · −0.05 | 0.60 (h2) · 0.40 · 0.03 / −0.12 · 0.09 (0.7) · −0.08 | 0.76 |
| `__leg_b_bot` | −b, less liquid half (gated) | halves (catalogue: b stronger here) | 0.57 (h2) · 0.53 · −0.27 / −0.16 · −0.07 (−0.8) · 0.46 · −0.24 | 0.50 (h2) · 0.40 · −0.19 / −0.18 · −0.06 (−0.6) · −0.08 | 0.79 |
| `__1530` | 15:30 panel, k = 3, λ = +0.5 | decision-time reading | 1.07 (h5) · 0.72 · 0.73 / 0.28 · 0.22 (1.6) · 0.32 · −0.00 | 0.64 (h5) · 0.26 · 0.21 / −0.11 · 0.16 (1.0) · −0.02 | 0.71 |
| `__1530_k1` | k = 1 (day t to 15:30 only) | grid | 0.93 (h5) · 0.47 · 0.48 / 0.18 · 0.28 (2.0) · 0.52 · −0.43 | 0.51 (h5) · 0.18 · 0.03 / −0.03 · 0.25 (1.4) · −0.23 | 0.71 |
| `__1530_k5` | k = 5 | grid | 1.08 (h5) · 0.84 · 0.73 / 0.38 · 0.22 (1.6) · 0.26 · 0.11 | 0.68 (h5) · 0.44 · 0.27 / 0.03 · 0.20 (1.2) · 0.07 | 0.67 |
| `__1530_lneg` | λ = −0.5 | grid | 1.00 (h2) · 0.76 · 0.68 / 0.33 · 0.44 (2.7) · 0.48 · 0.09 | 0.70 (h2) · 0.35 · 0.24 / −0.03 · 0.50 (2.5) · 0.00 | 0.96 |
| `__1530_l0` | λ = 0 | grid | 1.06 (h5) · 0.76 · 0.80 / 0.32 · 0.34 (2.2) · 0.33 · 0.08 | 0.69 (h5) · 0.33 · 0.24 / −0.05 · 0.34 (1.9) · 0.01 | 0.89 |
| `__1530_leg_a` | −a, k = 3 | single leg | 0.27 (h0) · 0.27 · 0.09 / 0.09 · 0.32 (3.1) · 0.77 · −0.60 | 0.30 (h2) · 0.22 · −0.08 / 0.06 · 0.49 (3.3) · −0.45 | 0.16 |
| `__1530_leg_b` | −b, k = 3 | single leg | 0.79 (h5) · 0.52 · 0.23 / 0.01 · 0.31 (2.1) · 0.31 · −0.07 | 0.46 (h5) · 0.10 · −0.22 / −0.36 · 0.28 (1.6) · −0.07 | 0.83 |
| `__1530_leg_c` | −c, k = 3 | single leg | 1.16 (h5) · 0.83 · 0.92 / 0.48 · 0.18 (1.4) · 0.34 · −0.13 | 0.83 (h5) · 0.47 · 0.51 / 0.20 · 0.21 (1.4) · −0.11 | 0.60 |
| `__1530_leg_b_top` | −b at 15:30, more liquid half | halves | 0.78 (h5) · 0.08 · 0.27 / −0.47 · 0.14 (1.4) · 0.31 · −0.07 | 0.38 (h5) · −0.24 · −0.30 / −0.72 · 0.11 (0.8) · −0.14 | 0.79 |
| `__1530_leg_b_bot` | −b at 15:30, less liquid half | halves | 0.88 (h0) · 0.88 · 0.48 / 0.48 · 0.27 (2.5) · 0.79 · −0.14 | 0.52 (h2) · 0.49 · −0.07 / 0.12 · 0.23 (2.0) · −0.06 | 0.55 |
| `__1530_k1_leg_b` | −b of day t to 15:30 alone | the purest test of b | 0.73 (h5) · 0.37 · 0.16 / 0.10 · 0.45 (3.0) · 0.52 · −0.40 | 0.38 (h10) · −0.00 · −0.19 / −0.22 · 0.41 (2.1) · −0.25 | 0.80 |
| `__1530_k1_leg_c` | −c of day t to 15:30 alone | the same for c | 0.94 (h5) · 0.39 · 0.55 / 0.15 · 0.18 (1.4) · 0.53 · −0.62 | 0.59 (h5) · 0.19 · 0.17 / 0.04 · 0.20 (1.2) · −0.48 | 0.59 |

**Controls (planned): the old library's leg reversals, retimed to decision 1 (raw log returns, as the old code).**

| Suffix | What it is | Styled | Plain | β rev |
|---|---|---|---|---|
| `__cv_d1_ctrl` | old `rev_close_vwap` a session later: −ln(close/vwap) of t−1 | 1.23 (h2) · 0.77 · 1.01 / 0.46 · −0.02 (−0.1) · 0.77 · −0.39 | 0.98 (h5) · 0.38 · 0.75 / 0.18 · −0.02 (−0.1) · −0.30 | 0.53 |
| `__cv1530_ctrl` | old `rev_close_vwap` at 15:30: −ln(last_1530/vwap_1530) | 0.86 (h5) · 0.28 · 0.44 / 0.04 · 0.14 (1.0) · 0.53 · −0.72 | 0.53 (h5) · 0.13 · 0.09 / −0.02 · 0.16 (0.9) · −0.56 | 0.60 |
| `__id5_1530_ctrl` | old `rev_id_5d` with day t to 15:30 | 0.95 (h2) · 0.90 · 0.58 / 0.42 · 0.26 (1.6) · 0.33 · 0.20 | 0.70 (h2) · 0.60 · 0.21 / 0.07 · 0.30 (1.6) · 0.12 | 0.93 |
| `__on5_ctrl` | old `rev_on_5d` as written (opens only) | 0.23 (h0) · 0.23 · −0.11 / −0.11 · 0.24 (2.3) · 0.55 · −0.60 | 0.42 (h0) · 0.42 · 0.08 / 0.08 · 0.43 (2.8) · −0.50 | 0.26 |

**Batch 2 (added after seeing batch 1).** Batch 1 showed three things:
- on the close panel the c leg alone beats the blend;
- −b has no residual;
- at 15:30 every reading is weaker, though day t's b leg has the largest IC.

So batch 2 tests the c leg's plateau and halves, and the doubt test as a book.

| Suffix | What is different | Why | Styled | Plain | β rev |
|---|---|---|---|---|---|
| `__leg_c_k1` | −c of t−1 alone | c plateau | 1.28 (h2) · 0.81 · 1.09 / 0.50 · 0.01 (0.1) · 0.77 · −0.34 | 1.01 (h5) · 0.41 · 0.81 / 0.20 · 0.01 (0.1) · −0.21 | 0.52 |
| **`__leg_c_k5`** | −c, 5-day kernel | c plateau | 1.31 (h2) · **1.21** · 1.16 / 0.96 · 0.07 (0.6) · 0.37 · −0.03 | 1.08 (h2) · 0.89 · 0.91 / 0.61 · 0.13 (0.8) · 0.09 | 0.50 |
| `__leg_c_top` | −c, more liquid half | halves | 1.24 (h5) · 0.95 · 1.05 / 0.66 · 0.14 (1.7) · 0.31 · −0.13 | 1.03 (h5) · 0.61 · 0.82 / 0.35 · 0.15 (1.3) · 0.05 | 0.47 |
| `__leg_c_bot` | −c, less liquid half | halves | 1.22 (h2) · 1.12 · 0.96 / 0.82 · −0.06 (−0.7) · 0.45 · −0.13 | 1.11 (h2) · 0.88 · 0.92 / 0.61 · −0.06 (−0.6) · −0.03 | 0.48 |
| `__leg_b_perp` | −b (k = 3) net of −c (k = 3) and −Z_3, cross-sectional OLS | doubt test, close panel | 0.32 (h10) · −0.20 · −0.15 / −0.55 · −0.18 (−2.3) · 0.23 · −0.80 | 0.15 (h40) · −0.61 · −0.07 / −0.77 · −0.31 (−2.5) · −0.38 | 0.23 |
| `__1530_k1_leg_b_perp` | −b(t) net of −c(t) and −z(close t−1 → 15:30 t) | doubt test, 15:30 | 0.57 (h10) · 0.45 · 0.20 / 0.30 · 0.15 (1.7) · 0.35 · −0.84 | 0.32 (h40) · 0.04 · 0.11 / −0.07 · 0.03 (0.2) · −0.35 | 0.18 |

That makes 32 expressions in total (22 + 4 + 6), all registered, none dropped. Four are controls, and two are doubt-test books. Batch 2's six were added after seeing results; `__leg_c_k5` among them is the top h0 of the thesis.

## 3. What I learned

1. **The catalogue's ordering of the legs holds; its claim for the new leg does not.**
   - On the close panel at h0: c 1.17, b 0.68, a 0.27. At 15:30: c 0.83, b 0.52, a 0.27.
   - b is "about half" of c in gross, but all of it is the 5-day reversal factor. Its residual after momentum and reversal is 0.04 (h0), and `mr_beta_rev` is 0.83.
   - a is near zero and slightly reverting, not continuing. Its residual is −0.04, and `rev_on_5d` retimed gives 0.23.
2. **The doubt test: −b has no information once −c is controlled for, on either panel.** This is the condition under which the catalogue says to doubt the thesis.
   - **P&L, close panel.** `__leg_b` regressed on `__leg_c` keeps a residual information ratio of −0.23 (β 0.88). On `__leg_c`, PS3 `__cc1`, PS14 `__z5` and PS31 `__1530_k1_ctrl` together it keeps −0.15 (R² 0.85).
   - **P&L, the other way.** `__leg_c` on `__leg_b` plus the same reversals keeps 0.97.
   - **P&L, 15:30.** `__1530_k1_leg_b` on `__1530_k1_leg_c` and the reversals keeps −0.44. It correlates 0.94 with the 1-day reversal at 15:30.
   - **Registered books.** −b net of −c and −Z_3 (`__leg_b_perp`) is −0.20 at h0, with IC t −2.3. The 15:30 version is 0.45 with IC t 1.7, but plain 0.04.
   - **Rank Fama-MacBeth regressions** of the next-day industry-relative return's rank on the legs' ranks (Newey-West t; `diag.py`):
     - close panel, k = 3: b given c is −0.02% (t −0.1); adding 1-day and 5-day reversal, −0.07% (t −0.4);
     - 15:30, k = 1: b given c is 0.29% (t 1.4), falling to −0.10% (t −0.5) once the 1-day and 5-day reversal at 15:30 enter.
   - **Value regressions** (raw next-day return in bp on centred ranks, the P&L view; `diag2.py`), close panel, k = 3: b given c is 0.29 bp per unit rank (t 0.2), while c given b is 2.51 bp (t 2.3).
   - **The b leg by size half** points both ways:
     - on the close panel, top 0.70 and bottom 0.53;
     - at 15:30, top 0.08 and bottom 0.88. Here b's IC t is 2.5 in the bottom half, and its rank regression given c is 0.50% (t 2.7). But with the 15:30 1-day and 5-day reversals added, it falls to 0.18% (t 0.9).

   The prediction "b stronger in the bottom half" holds only at 15:30, and there only as part of the reversal.
3. **λ does not matter.** For λ = −0.5 / 0 / +0.5 the close panel gives 0.94 / 0.98 / 0.97, and 15:30 gives 0.76 / 0.76 / 0.72. Lower λ only adds reversal-factor loading (β rev 0.92 → 0.66 on the close panel). The look-back k = 1 / 3 / 5 gives 0.59 / 0.97 / 0.98: a shelf from k = 3, as the catalogue expected.
4. **The blend is worse than its c leg.** The catalogue main is 0.97 at h0 against 1.17 for −c alone, with residual 0.56 against 0.89. The −b term adds only 5-day reversal, which dilutes c's distinct part. This is the diagnosis behind batch 2.
5. **The c leg works on the close panel and gets weaker at 15:30. The forward legs show why** (`diag.py`; rank IC of day t's 15:30 c leg, k = 1, against each later leg):
   - 15:30 → close of t: 4.53% (t 30.4). This is not earned by a close fill.
   - Overnight into t+1: 1.49% (t 8.3).
   - Open → close of t+1: −0.29% (t −1.7).
   - Close-to-close t+1 nets to 0.21% (t 1.2).

   The 15:30 price's distance from the session VWAP is mostly undone in the last half hour and the closing auction, partly by bid-ask bounce in a last-trade price, and the next session gives a little back. The full-day c, measured at the official close with the auction in it, is a different quantity: the day's closing pressure. It pays a session later, without any 15:30 information. The old `rev_close_vwap` at 15:30 (`__cv1530_ctrl`) is 0.28 at h0; a session later (`__cv_d1_ctrl`) it is 0.77. So the old 1.28 depended on reading and trading the same close.
6. **The c leg keeps paying beyond one day.** Its k = 1 / 3 / 5 kernels give 0.81 / 1.17 / 1.21 at h0. The two older days add to the newest one, which on its own is PS3's `__cvx` (0.81 at h0 on the current panel; P&L correlation 1.00 with `__leg_c_k1`).
7. **Why the IC is near zero although the book earns 1.17.** The rank IC of `__leg_c` is 0.08% (t 0.7), and only 6 of 10 years have a positive IC. The decile profile of −c (close panel, k = 3; mean / median next-day industry-relative return in bp; `diag2.py`):
   - D1: −1.9 / −0.8;
   - D5: −0.6 / −0.7;
   - D10: +0.65 / −0.5.

   The means rise monotonically, and the extreme deciles have the largest moves (mean |x| 134-137 bp against 122 in the middle), but the medians are flat. The edge is in the size of the tail names' reversals, not in their ranks. A rank IC can't see it, and a value regression winsorised at 1/99 sees half of it (t 1.9-2.3).
   - It is not a handful of outliers. The top 1% of name-days carry 11.9% of absolute P&L and the top 10 names 1.5%. Clipping daily returns at ±30% gives 1.20 against 1.17.
   - The largest name-days are real biotech and meme moves (ICPT 2014-01-09, ITCI 2019-12-23, SRPT 2012-10-03, GME 2021-01-26/27, AIMT 2020-08-31). None is flagged `suspect`.

## 4. Robustness (`ex`)

**`__leg_c` (main).**
- **Half-lives (styled):** 1.17 / 1.35 / 1.27 / 1.09 / 0.79 / 0.49 / 0.35 at h0 / 2 / 5 / 10 / 20 / 40 / 60. Plain: 0.76 / 1.09 / 1.05 / 0.88 / 0.64 / 0.43 / 0.34.
- **Years (styled, h0):** 2.56 / 2.74 / −0.63 / 2.28 / 0.89 / 1.30 / 0.70 / −0.74 / 2.58 / 0.34 for 2012-2021, so 8 of 10 positive (2014 and 2019 negative).
- **Years (plain, h0):** 1.31 / 2.59 / 0.10 / 1.87 / 0.14 / 0.74 / 0.50 / 0.06 / 2.07 / −0.78, so 9 of 10 positive.
- **Plateau:**
  - k = 1 / 3 / 5: 0.81 / 1.17 / 1.21;
  - halves (gated): top 0.95, bottom 1.12;
  - size terciles of P&L: low 0.76, mid 1.16, high 0.64 (shares 29 / 47 / 24%).
- **Neutralisation:** styled 1.17, plain 0.76; residual after momentum and reversal 0.89 / 0.48. `mr_beta_rev` is 0.51.
- **Sides:** long 1.14, short 1.07.
- **Breadth:** a median of 1,997 names a day (of 2,000 members). The score is ungated, so the book holds the whole universe.
- **Against the library** (daily P&L at h0, `ex`):

  | Control | Correlation |
  |---|---|
  | PS3 `__cvx` | 0.83 |
  | `__cv_d1_ctrl` | 0.81 |
  | PS18's main | 0.76 |
  | PS14's main | 0.74 |
  | `__id5_1530_ctrl` | 0.71 |
  | PS3 `__cc1` | 0.67 |
  | PS3 `__cc5` | 0.65 |
  | PS3's main `__v2o_vol` | 0.62 |
  | PS14 `__rev21_ctrl` | 0.53 |
  | `pca_s` | 0.29 |
  | `__on5_ctrl` | 0.13 |
  | PS55's main | −0.02 |

  - On the eight reversal controls together (`__cc1`, `__cc5`, `__cvx`, `__rev21_ctrl`, `__cv_d1_ctrl`, `__id5_1530_ctrl`, `__on5_ctrl`, `pca_s`): R² 0.80, residual information ratio 0.63.
  - On the six mains and controls (PS3, PS14, PS55, PS18 mains, `pca_s`, `__rev21_ctrl`): R² 0.66, residual 0.70.
- **Turnover:** 0.45 a day at h2. Net −0.08 at the best-net half-life.

**Runners-up.**
- **`__leg_c_k5`** (top h0, post-hoc): half-lives 1.21 / 1.31 / 1.21 / 1.02 / 0.73 / 0.44 / 0.31. Years: 8 of 10 positive (2014 −0.33, 2019 −0.73). P&L correlation with `__leg_c` is 0.96, so it is the same signal.
- **`(main)`**, the catalogue blend: half-lives 0.97 / 1.13 / 1.12 / 1.02 / 0.78 / 0.50 / 0.34. Years: 8 of 10 positive (2014 −0.66, 2019 −1.00).
  - It correlates 0.77 / 0.75 with PS3 `__cc1` / `__cc5`.
  - On the eight reversal controls its residual is 0.37 (R² 0.86).

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

The main and both runners-up were fixed before the run (choice written to `C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/scale/PS2/cf_choice.txt`), and all three were run once, together. Same cell format as section 2.

| Suffix | Styled | Plain | Styled by half-life (h0 … h60) | By year at h0 (styled / plain) |
|---|---|---|---|---|
| `__leg_c` (main) | 0.85 (h0) · 0.85 · 0.93 / 0.93 · −0.05 (−0.2) · 0.83 · −0.21 | 1.17 (h0) · 1.17 · 0.67 / 0.67 · 0.32 (0.7) · −0.24 | 0.85, 0.32, 0.07, 0.15, 0.28, 0.32, 0.36 | 2022 0.78 / 1.62; 2023 1.05 / 0.42 |
| `__leg_c_k5` | 0.68 (h0) · 0.68 · 0.77 / 0.77 · −0.18 (−0.7) · 0.73 · −0.21 | 0.83 (h0) · 0.83 · 0.17 / 0.17 · −0.04 (−0.1) · −0.24 | 0.68, 0.13, −0.04, 0.07, 0.19, 0.21, 0.29 | 2022 0.49 / 1.07; 2023 1.01 / 0.49 |
| `(main)` catalogue | 0.97 (h0) · 0.97 · 1.20 / 1.20 · 0.05 (0.2) · 0.82 · −0.24 | 1.62 (h0) · 1.62 · 1.19 / 1.19 · 0.68 (1.2) · 0.33 | 0.97, 0.82, 0.40, 0.25, 0.24, 0.30, 0.24 | 2022 0.89 / 2.04; 2023 1.19 / 1.05 |

**Reading.**
- **The main held:** 0.85 at h0 against 1.17 on `ex`, positive in both years and both versions (plain 1.17). Its residual after momentum and reversal is 0.93.
  - Unlike the 15:30 reversal alphas (PS55 2.26 → −0.20, PS56 2.67 → 0.51), this reading uses no information from day t.
- **The edge is faster on `cf`.** At h0 it is 0.85, but only 0.32 at h2 and 0.07 at h5, against a peak at h2 on `ex`. The rank IC is again about zero (t −0.2), as on `ex`.
  - The long side carries more (long 1.02, short 0.51).
  - Clipping daily returns at ±30% gives 0.76.
- **The catalogue blend did better on `cf`:** 0.97 styled, 1.62 plain, residual 1.20. **Not promoted**: the main was fixed before `cf`. Two years give a standard error of about 0.7 on a Sharpe, so the 0.12 between them is noise.
- **`__leg_c_k5`,** the `ex` top, was the weakest of the three on `cf` (0.68).

## 6. Recommendation

- **Main: `r2_ps2_rev_three_leg__leg_c`.**
  - Construction: minus the industry-relative VWAP → close leg, ln(close/VWAP) minus its industry mean, over σ_id, summed over the three newest full sessions with weights 1, 0.71, 0.5 (close panel: bars to t−1). It is bought at the close of t.
  - `ex`: 1.17 at h0 (1.35 at h2), residual 0.89, plain 0.76; 8 of 10 years positive; 1,997 names a day.
  - `cf`: 0.85 at h0 (plain 1.17).
- **Why this main (decision 16).**
  - **Breadth is not the issue:** every candidate holds the whole universe.
  - **It is the most distinct strong reading.** Its residual after the library's reversals is 0.63-0.70, against 0.37 for the catalogue blend. The blend's extra −b and λ·a terms only add the 5-day reversal factor (point 3.4).
  - **It was planned before any result and sits on a plateau** (k = 3 and 5 give 1.17 and 1.21).
  - **The top h0 is `__leg_c_k5`** (1.21). It was added after seeing results, is the same signal (correlation 0.96) and differs by noise, so it went to `cf` as a runner-up.
  - **Its one weakness is the IC:** t 0.7, positive in 6 of 10 years. The P&L comes from the size of the tail names' reversals, not their ranks (point 3.7).
- **Runners-up:**
  1. `__leg_c_k5` (top h0): `ex` 1.21, `cf` 0.68.
  2. The catalogue main (three-leg blend, k = 3, λ = +0.5, close panel): `ex` 0.97, `cf` 0.97 (plain 1.62).
- **Expressions tried:** 32 registered and evaluated on `ex` (4 retimed old-library controls, 2 doubt-test books; 6 added after seeing batch 1). 3 run once on `cf`.
- **What the thesis turned out to be.**
  - The catalogue's ranking of the legs (c > b > a) holds, but its new leg does not. −b has no information once −c and the 1-day / 5-day reversal are controlled for, in P&L and in IC, on both panels. That is the catalogue's own doubt condition.
  - What survives is the VWAP → close leg on full days, traded a session later. It is distinct from the library's plain reversals (residual about 0.65), and the decision-time version of the library's old best cheap signal.
  - At 15:30 the c leg is mostly spent by the close of the same day.
- **For the user to judge:**
  1. Whether the catalogue blend should stand beside `__leg_c` in the model. It held better on `cf` (0.97 against 0.85) but is more reversal-factor (residual 0.37 on `ex`). As model features, `__leg_c` and PS14 / PS3's reversals together span it.
  2. The near-zero rank IC on both windows. It is a property of the payoff (the means of tail names), not a fluke of a few days, but a rank-based model feature will see less of it than the P&L does. A `transform="z"` version was not tried.
  3. Costs: turnover is about 0.45 a day at h2, and net is about 0 on `ex` (best-net −0.08). The c leg is a closing-pressure signal, so executing at the close on the names whose c is extreme is the natural lever. Smoothing belongs to the strategy (decision 14).

## 7. Harness gaps or data problems

- **`data_readiness.md` is out of date on VWAP.** After the rebuild, 97.9% of `ex` member-days carry the tick VWAP (bottom half 96.6%), so PS2, PS12, PS33 and PS34 are no longer "partial" for that reason. There is still no per-session flag in the panel; I matched tick-summary rows by hand.
- **The leak gate holds back the old `rev_close_vwap` and `rev_id_5d`,** because they read the close of t. Old-library comparisons need retimed copies (registered here as `__*_ctrl`).
- **Rank IC against P&L.** For skewed reversal payoffs the tear sheet's IC column (rank) says nothing while the P&L earns. A decile-mean profile, or a value-weighted IC, in the tear sheet would show where the edge sits.
- **No new data problems.** The largest `ex` name-days are real moves, none flagged `suspect`.
- **Wall time:** batches waited up to two minutes for a slot, and each two-way evaluation took 45-65 s. The two rank Fama-MacBeth diagnostics took about 15 minutes, a per-day `lstsq` over 2,500 sessions × 24 fits.
