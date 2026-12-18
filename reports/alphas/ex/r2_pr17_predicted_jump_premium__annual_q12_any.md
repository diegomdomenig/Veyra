# r2_pr17_predicted_jump_premium__annual_q12_any

As __annual_q12_w14 on price-volume or volume-only events.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.05** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.98 / 0.98 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.00 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 44% / 10% / 14% |
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 1.80 |
| IC t-stat (Newey-West, 10 lags) | 5.43 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0043 / 5.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.43 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.18% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / 0.12% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.59.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.76 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.05 | 0.76 |
| residual Sharpe after momentum and reversal | 0.98 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.67 |
| rank IC x 100 | 0.43 | 0.18 |
| IC t-stat | 5.43 | 2.32 |
| P&L t-stat, gross, unsmoothed | 2.92 | 2.13 |
| Sharpe, gross, best-net half-life | 0.33 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.64 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.05 | **0.98** | 0.09 | -0.00 | 0.13 |
| unsmoothed (h0) | 1.05 | 0.98 | 0.09 | -0.00 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.17 | 0.38 | -0.03 | -0.00 | 0.20 | 0.54 | -0.04 | 0.48 | -0.02 | -0.44 | -0.43 | -0.42 | -0.38 | 0.40 | 0.64 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.43 | 1.05 | -1.60% | 2.51% | 19.9% |
| 2 | -0.83 | 0.90 | -1.02% | 1.87% | 14.8% |
| 5 | -0.66 | 0.70 | -0.89% | 1.57% | 12.5% |
| 10 | -0.56 | 0.48 | -0.84% | 1.31% | 10.4% |
| 20 | -0.38 | 0.36 | -0.65% | 1.02% | 8.1% |
| 40 | -0.17 | 0.34 | -0.34% | 0.77% | 6.1% |
| 60 | -0.09 | 0.33 | -0.18% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.40 | 0.34 | 0.31 | 0.26 | 0.19 | 0.16 | 0.13 | 0.08 | 0.04 | 0.03 | 0.02 | -0.01 | -0.04 | -0.04 | -0.03 | -0.04 | -0.02 | -0.01 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.70 | 2.04 | -1.30 | 2.04 | -1.30 | -0.12 | -0.79 |
| 2013 | 0.35 | 0.25 | -3.14 | 0.25 | -3.14 | -0.17 | -0.96 |
| 2014 | 0.47 | 1.66 | -1.79 | 1.66 | -1.79 | -0.92 | -1.69 |
| 2015 | 0.53 | 1.08 | -1.90 | 1.08 | -1.90 | 1.72 | 1.21 |
| 2016 | 0.39 | -0.10 | -2.58 | -0.10 | -2.58 | -1.30 | -1.75 |
| 2017 | 0.26 | 0.43 | -2.68 | 0.43 | -2.68 | 0.72 | 0.14 |
| 2018 | 0.42 | 1.07 | -1.67 | 1.07 | -1.67 | 0.50 | 0.02 |
| 2019 | 0.29 | 1.51 | -1.16 | 1.51 | -1.16 | -0.45 | -0.88 |
| 2020 | 0.62 | 2.50 | 0.98 | 2.50 | 0.98 | 1.84 | 1.59 |
| 2021 | 0.26 | -0.13 | -2.08 | -0.13 | -2.08 | -0.12 | -0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.05

- Top 1% of name-days: 44% of the gross P&L (10% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 1.08% against 1.16%).
- Against the market: long side 0.87% a year (Sharpe 1.30), short side 0.30% (Sharpe 0.33; positive = its names lagged the market); long share 74%. Raw: long 8.73%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.20% | 0.30 | 0.32 |
| mid | 30% | 0.35% | 0.53 | 0.33 |
| high | 53% | 0.61% | 0.90 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.036% | 3.1% | 2331 |
| BOOT@2014-10-30 | BOOT | 0.028% | 2.4% | 1288 |
| TDSC@2004-01-02 | DDD | -0.028% | -2.4% | 2420 |
| W@2014-10-02 | W | 0.028% | 2.4% | 1391 |
| AVGO@2009-08-06 | AVGO | 0.026% | 2.3% | 2517 |
| CONN@2004-01-02 | CONN | 0.026% | 2.2% | 1970 |
| AL@2011-04-19 | AL | 0.025% | 2.1% | 2271 |
| FLR@2004-01-02 | FLR | 0.024% | 2.1% | 2517 |
| CDT@2004-01-02 | BDC | -0.024% | -2.1% | 2517 |
| SYNA@2004-01-02 | SYNA | 0.022% | 1.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00088 | 146.0% | 0.1278% | 1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00105 | 120.1% | -0.1262% | -1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00076 | 151.2% | 0.1153% | 1.0% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | -0.00161 | -69.2% | 0.1113% | 1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00085 | 130.4% | -0.1112% | -1.0% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00117 | 92.8% | -0.1087% | -0.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00081 | 134.8% | 0.1086% | 0.9% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00130 | 80.4% | -0.1047% | -0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00058 | 168.1% | 0.0980% | 0.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00101 | 92.7% | 0.0939% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.27 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **6,554**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
