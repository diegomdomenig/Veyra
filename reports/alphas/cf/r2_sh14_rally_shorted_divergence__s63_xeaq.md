# r2_sh14_rally_shorted_divergence__s63_xeaq

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (63, 252), T from q* without the earnings-reaction days (rows a .. a+4 of every release blanked; XS19).

Family SH, catalogue idea SH14; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.63** |
| Sharpe, gross, unsmoothed | 1.63 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.62 / 1.62 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.64 / 1.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 11% / 27% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 1.33 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 45% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.45% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.10% / 1.03% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.63 | 1.26 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.63 | 1.26 |
| residual Sharpe after momentum and reversal | 1.62 | 1.18 |
| Sharpe, gross, returns clipped at ±30% | 1.64 | 1.24 |
| rank IC x 100 | 0.17 | 0.06 |
| IC t-stat | 1.33 | 0.44 |
| P&L t-stat, gross, unsmoothed | 2.13 | 1.67 |
| Sharpe, gross, best-net half-life | 0.84 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.63 | **1.62** | 0.02 | -0.01 | 0.01 |
| unsmoothed (h0) | 1.63 | 1.62 | 0.02 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.01 | 0.27 | 0.02 | 0.05 | 0.12 | 0.11 | -0.02 | -0.21 | -0.01 | -0.14 | -0.16 | -0.28 | -0.13 | 0.09 | 0.26 | 0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | 1.63 | -0.41% | 2.02% | 16.0% |
| 2 | 0.26 | 1.36 | 0.30% | 1.05% | 8.3% |
| 5 | 0.24 | 1.09 | 0.29% | 0.77% | 6.1% |
| 10 | 0.11 | 0.82 | 0.13% | 0.62% | 4.9% |
| 20 | 0.02 | 0.63 | 0.02% | 0.50% | 4.0% |
| 40 | 0.19 | 0.72 | 0.24% | 0.43% | 3.4% |
| 60 | 0.34 | 0.84 | 0.45% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.14 | 0.15 | 0.12 | 0.10 | 0.12 | 0.07 | 0.06 | 0.09 | 0.15 | 0.13 | 0.10 | 0.11 | 0.11 | 0.09 | 0.11 | 0.07 | 0.04 | 0.07 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.19 | 2.25 | 0.29 | 2.25 | 0.29 | 1.14 | 0.65 |
| 2023 | 0.16 | 1.00 | -1.01 | 1.00 | -1.01 | 0.50 | -0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.63

- Top 1% of name-days: 66% of the gross P&L (11% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 1.64 (return a year 1.84% against 1.86%).
- Against the market: long side -0.17% a year (Sharpe -0.07), short side 2.05% (Sharpe 0.90; positive = its names lagged the market); long share -9%. Raw: long 0.72%, short 1.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.02% | 0.03 | 0.31 |
| mid | 32% | 0.60% | 0.75 | 0.34 |
| high | 67% | 1.24% | 1.87 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.122% | 6.5% | 481 |
| MSTR@2004-01-02 | MSTR | 0.091% | 4.9% | 501 |
| PRTA@2012-12-21 | PRTA | 0.088% | 4.7% | 501 |
| NVDA@2004-01-02 | NVDA | 0.073% | 3.9% | 501 |
| UPST@2020-12-16 | UPST | 0.073% | 3.9% | 480 |
| APLS@2017-11-09 | APLS | -0.070% | -3.8% | 501 |
| TGI@2004-01-02 | TGI | -0.069% | -3.7% | 501 |
| ELF@2016-09-22 | ELF | 0.068% | 3.7% | 501 |
| NVCR@2015-10-02 | NVCR | 0.066% | 3.5% | 501 |
| SI@2019-11-07 | SI | 0.066% | 3.5% | 314 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00086 | 118.4% | -0.1018% | -2.8% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00101 | 97.0% | -0.0982% | -2.7% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | 0.00114 | 82.5% | 0.0938% | 2.5% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00077 | 109.2% | -0.0843% | -2.3% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00092 | 87.5% | 0.0803% | 2.2% |  |
| 2023-07-26 | VICR@2004-01-02 | VICR | -0.00128 | 57.7% | -0.0738% | -2.0% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00057 | 124.8% | -0.0706% | -1.9% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00081 | 82.8% | 0.0669% | 1.8% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | 0.00067 | 99.7% | 0.0663% | 1.8% |  |
| 2023-10-10 | AKRO@2019-06-20 | AKRO | -0.00104 | -62.6% | 0.0654% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.26 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **4,026**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
