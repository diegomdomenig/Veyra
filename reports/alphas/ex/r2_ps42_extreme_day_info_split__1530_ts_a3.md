# r2_ps42_extreme_day_info_split__1530_ts_a3

__1530_ts with the fade at ages 1 .. 3.

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.06** |
| Sharpe, gross, unsmoothed | 1.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.04 / 1.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.08 / 1.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 17% / 7% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.80 |
| IC t-stat (Newey-West, 10 lags) | 1.75 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0092 / 2.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / 0.25% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 67% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.06 | 0.94 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 1.06 | 0.84 |
| residual Sharpe after momentum and reversal | 1.04 | 0.90 |
| Sharpe, gross, returns clipped at ±30% | 1.08 | 0.98 |
| rank IC x 100 | 0.14 | 0.12 |
| IC t-stat | 1.75 | 1.30 |
| P&L t-stat, gross, unsmoothed | 3.08 | 2.63 |
| Sharpe, gross, best-net half-life | 0.42 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.06 | **1.04** | -0.02 | 0.09 | 0.00 |
| unsmoothed (h0) | 1.06 | 1.04 | -0.02 | 0.09 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.05 | -0.01 | -0.01 | -0.03 | 0.06 | 0.20 | -0.01 | 0.12 | 0.04 | -0.10 | -0.06 | 0.02 | -0.02 | 0.03 | 0.07 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | 1.06 | -5.05% | 14.39% | 114.2% |
| 2 | -0.11 | 1.05 | -0.59% | 5.82% | 46.2% |
| 5 | -0.14 | 0.76 | -0.51% | 2.94% | 23.4% |
| 10 | -0.27 | 0.50 | -0.63% | 1.58% | 12.6% |
| 20 | -0.16 | 0.46 | -0.31% | 0.95% | 7.6% |
| 40 | -0.05 | 0.44 | -0.10% | 0.65% | 5.1% |
| 60 | -0.02 | 0.42 | -0.05% | 0.57% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.12 | 0.02 | -0.02 | 0.03 | 0.12 | 0.15 | 0.02 | 0.01 | -0.06 | 0.14 | 0.04 | 0.04 | -0.05 | 0.06 | 0.02 | 0.09 | 0.06 | -0.02 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 1.03 | -0.75 | 1.03 | -0.75 | -0.35 | -0.74 |
| 2013 | 0.08 | 2.57 | -0.00 | 2.57 | -0.00 | 0.12 | -0.59 |
| 2014 | -0.26 | 0.64 | -1.63 | 0.64 | -1.63 | -0.06 | -0.60 |
| 2015 | 0.26 | 1.84 | 0.23 | 1.84 | 0.23 | 0.77 | 0.22 |
| 2016 | 0.14 | 0.23 | -1.22 | 0.23 | -1.22 | -0.17 | -0.74 |
| 2017 | 0.28 | 1.67 | -0.03 | 1.67 | -0.03 | 0.94 | 0.48 |
| 2018 | -0.26 | -1.67 | -3.73 | -1.67 | -3.73 | 0.61 | 0.03 |
| 2019 | -0.16 | 0.91 | -0.59 | 0.91 | -0.59 | 0.30 | -0.16 |
| 2020 | 1.17 | 2.00 | 0.93 | 2.00 | 0.93 | 1.43 | 1.10 |
| 2021 | 0.12 | 1.31 | 0.24 | 1.31 | 0.24 | 0.12 | -0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.06

- Top 1% of name-days: 69% of the gross P&L (17% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 9.05% against 9.51%).
- Against the market: long side 1.17% a year (Sharpe 0.18), short side 8.31% (Sharpe 1.29; positive = its names lagged the market); long share 12%. Raw: long 5.38%, short 4.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 4.46% | 0.82 | 0.23 |
| mid | 48% | 4.61% | 0.88 | 0.23 |
| high | 5% | 0.44% | 0.11 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IPOC@2020-06-12 | CLOV | 0.439% | 4.6% | 2 |
| ALNY@2004-05-28 | ALNY | 0.377% | 4.0% | 50 |
| DCPH@2017-09-28 | DCPH | -0.360% | -3.8% | 24 |
| DPII@2004-01-02 | INFI | -0.296% | -3.1% | 23 |
| LE@2014-04-07 | LE | 0.296% | 3.1% | 16 |
| ZFGN@2014-06-19 | ZFGN | 0.278% | 2.9% | 5 |
| ESPR@2013-06-26 | ESPR | -0.278% | -2.9% | 49 |
| SGMO@2004-01-02 | SGMO | -0.272% | -2.9% | 32 |
| EBIX@2004-01-02 | EBIX | 0.263% | 2.8% | 89 |
| REGI@2012-01-19 | REGI | 0.250% | 2.6% | 46 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.05130 | 85.8% | 4.4029% | 4.6% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.04164 | 79.9% | -3.3292% | -3.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.02401 | 134.8% | 3.2376% | 3.4% |  |
| 2015-10-13 | ZFGN@2014-06-19 | ZFGN | -0.10438 | -28.9% | 3.0160% | 3.2% |  |
| 2019-12-17 | REGI@2012-01-19 | REGI | 0.10585 | 26.9% | 2.8499% | 3.0% |  |
| 2019-09-05 | LE@2014-04-07 | LE | 0.07434 | 35.2% | 2.6137% | 2.8% |  |
| 2021-06-03 | BBBY@2004-01-02 | BBBY | 0.08284 | -27.8% | -2.3038% | -2.4% |  |
| 2019-07-23 | LCI@2004-01-02 | LCI | 0.11350 | -19.5% | -2.2107% | -2.3% |  |
| 2020-08-11 | OMER@2009-10-08 | OMER | 0.07913 | -25.5% | -2.0153% | -2.1% |  |
| 2015-09-09 | THRX@2004-10-05 | THRX | -0.09541 | -21.1% | 2.0097% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.10 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **38,278**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
