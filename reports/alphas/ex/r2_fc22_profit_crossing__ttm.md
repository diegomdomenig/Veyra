# r2_fc22_profit_crossing__ttm

net_income_ttm crossing zero (x > 0 > x[1] or x < 0 < x[1], x[1] the previous quarter's, public by then) with the quarter's net_income_q of the new sign, dated at the 10-Q (t_Q); score +-min(|net_income_ttm| / assets[1] / 0.04, 1); held 120 sessions; other universe names 0; no position on sessions with fewer than 30 live events (FC22 b, the index rule).

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.03** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.17 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.06 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1396% / 32% / -155% |
| rank IC (1 session ahead), mean | -0.0032 |
| IC information ratio, annualised | -0.62 |
| IC t-stat (Newey-West, 10 lags) | -1.99 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | 0.0061 / 3.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.09 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -1.10 |
| annual return, net of 5 bps | -0.86% |
| daily turnover | 5.6% |
| cost-model cost a year | 2.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / -0.42% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.03 | 0.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.03 | 0.02 |
| residual Sharpe after momentum and reversal | -0.17 | -0.00 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | 0.06 |
| rank IC x 100 | -0.32 | 0.00 |
| IC t-stat | -1.99 | 0.03 |
| P&L t-stat, gross, unsmoothed | 0.09 | 0.06 |
| Sharpe, gross, best-net half-life | 0.03 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.24 |
| best-net half-life | 0 | 0 |
| style R² | 0.25 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.03 | **-0.17** | 0.30 | -0.00 | 0.23 |
| unsmoothed (h0) | 0.03 | -0.17 | 0.30 | -0.00 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.13 | -0.00 | 0.03 | -0.03 | -0.00 | 0.42 | -0.00 | 0.08 | 0.15 | -0.15 | -0.21 | -0.02 | -0.05 | 0.20 | 0.25 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 0.03 | -0.86% | 0.70% | 5.6% |
| 2 | -0.32 | -0.03 | -0.89% | 0.55% | 4.4% |
| 5 | -0.37 | -0.10 | -1.02% | 0.50% | 3.9% |
| 10 | -0.39 | -0.13 | -1.07% | 0.46% | 3.6% |
| 20 | -0.40 | -0.15 | -1.07% | 0.42% | 3.3% |
| 40 | -0.41 | -0.16 | -1.04% | 0.39% | 3.1% |
| 60 | -0.42 | -0.17 | -1.04% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.32 | -0.27 | -0.25 | -0.24 | -0.21 | -0.22 | -0.19 | -0.20 | -0.21 | -0.21 | -0.19 | -0.20 | -0.21 | -0.21 | -0.21 | -0.22 | -0.23 | -0.23 | -0.22 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 0.34 | -0.04 | 0.34 | -0.04 | 0.34 | -0.04 |
| 2013 | -0.45 | -1.64 | -2.11 | -1.64 | -2.11 | -1.64 | -2.11 |
| 2014 | -0.57 | -0.35 | -0.74 | -0.35 | -0.74 | -0.35 | -0.74 |
| 2015 | -1.48 | 1.14 | 0.84 | 1.14 | 0.84 | 1.14 | 0.84 |
| 2016 | -0.29 | -1.07 | -1.37 | -1.07 | -1.37 | -1.07 | -1.37 |
| 2017 | -0.40 | 1.53 | 1.11 | 1.53 | 1.11 | 1.53 | 1.11 |
| 2018 | -0.21 | -0.48 | -0.90 | -0.48 | -0.90 | -0.48 | -0.90 |
| 2019 | -0.22 | -0.88 | -1.22 | -0.88 | -1.22 | -0.88 | -1.22 |
| 2020 | -0.49 | -0.21 | -0.46 | -0.21 | -0.46 | -0.21 | -0.46 |
| 2021 | 0.95 | 2.15 | 1.74 | 2.15 | 1.74 | 2.15 | 1.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.03

- Top 1% of name-days: -1396% of the gross P&L (32% of the absolute contributions); top 10 names: -155%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.16% against 0.09%).
- Against the market: long side 0.49% a year (Sharpe 0.20), short side -0.42% (Sharpe -0.14; positive = its names lagged the market); long share 667%. Raw: long 8.37%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -222% | -0.19% | -0.11 | 0.36 |
| mid | 174% | 0.15% | 0.09 | 0.34 |
| high | 148% | 0.13% | 0.10 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.120% | 141.2% | 1929 |
| CRAY@2004-01-02 |  | -0.099% | -116.6% | 1658 |
| SSP@2004-01-02 | SSP | 0.094% | 110.8% | 2055 |
| KNDI@2008-03-18 | KNDI | -0.088% | -103.8% | 1007 |
| HCM@2004-01-02 | WAC | -0.080% | -94.4% | 1110 |
| SYNA@2004-01-02 | SYNA | -0.079% | -92.5% | 2517 |
| AMED@2004-01-02 | AMED | -0.077% | -91.0% | 2517 |
| FCX@2004-01-02 | FCX | 0.077% | 90.9% | 2497 |
| BCEI@2011-12-15 |  | 0.077% | 90.5% | 1590 |
| ANF@2004-01-02 | ANF | -0.077% | -90.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00587 | -87.3% | -0.5123% | -60.3% | yes |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00557 | 83.0% | -0.4619% | -54.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00395 | 114.4% | -0.4514% | -53.1% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.00922 | -44.4% | 0.4090% | 48.1% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00689 | 55.4% | 0.3813% | 44.9% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00450 | 84.2% | -0.3790% | -44.6% |  |
| 2016-10-27 | CYH@2004-01-02 | CYH | -0.00743 | -49.7% | 0.3687% | 43.4% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00484 | 75.0% | -0.3629% | -42.7% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00503 | 70.5% | -0.3544% | -41.7% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00317 | 108.3% | 0.3438% | 40.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | -0.35 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **67,965**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
