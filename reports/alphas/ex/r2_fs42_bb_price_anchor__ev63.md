# r2_fs42_bb_price_anchor__ev63

The main score only in the 63 sessions after the quarter became available (the disclosure drift); other names at 0.

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.41 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.43 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 80% / 13% / 10% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -1.01 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0018 / -0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.31 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 7.3% |
| cost-model cost a year | 2.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.67% / -0.50% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.37 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.43 | 0.37 |
| residual Sharpe after momentum and reversal | 0.41 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.37 |
| rank IC x 100 | -0.06 | -0.08 |
| IC t-stat | -1.01 | -1.31 |
| P&L t-stat, gross, unsmoothed | 1.31 | 1.24 |
| Sharpe, gross, best-net half-life | 0.34 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | 0.11 |
| best-net half-life | 2 | 5 |
| style R² | 0.42 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.43 | **0.41** | -0.40 | 0.37 | 0.39 |
| unsmoothed (h0) | 0.43 | 0.41 | -0.40 | 0.37 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.26 | -0.06 | -0.11 | 0.07 | 0.12 | -0.50 | -0.28 | -0.16 | -0.20 | 0.22 | 0.27 | 0.24 | 0.22 | -0.13 | 0.42 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.43 | -0.49% | 1.81% | 14.3% |
| 2 | 0.00 | 0.34 | 0.01% | 0.92% | 7.3% |
| 5 | -0.02 | 0.25 | -0.08% | 0.68% | 5.4% |
| 10 | -0.11 | 0.13 | -0.37% | 0.54% | 4.3% |
| 20 | -0.21 | 0.01 | -0.67% | 0.45% | 3.5% |
| 40 | -0.26 | -0.06 | -0.81% | 0.38% | 3.0% |
| 60 | -0.30 | -0.11 | -0.92% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.04 | -0.06 | -0.06 | -0.10 | -0.10 | -0.10 | -0.10 | -0.10 | -0.10 | -0.10 | -0.10 | -0.10 | -0.09 | -0.10 | -0.10 | -0.09 | -0.08 | -0.09 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 1.63 | 0.86 | 1.63 | 0.86 | 1.87 | 1.44 |
| 2013 | -0.13 | -0.34 | -1.21 | -0.34 | -1.21 | -0.47 | -0.99 |
| 2014 | 0.10 | -0.36 | -1.18 | -0.36 | -1.18 | -0.48 | -0.96 |
| 2015 | -0.38 | -1.04 | -1.65 | -1.04 | -1.65 | -1.08 | -1.43 |
| 2016 | -0.09 | -0.07 | -0.83 | -0.07 | -0.83 | -0.23 | -0.66 |
| 2017 | -0.05 | -0.02 | -0.80 | -0.02 | -0.80 | 0.05 | -0.39 |
| 2018 | -0.29 | -0.82 | -1.39 | -0.82 | -1.39 | -1.11 | -1.44 |
| 2019 | 0.19 | 1.63 | 0.97 | 1.63 | 0.97 | 1.61 | 1.24 |
| 2020 | 0.09 | 1.41 | 1.09 | 1.41 | 1.09 | 1.39 | 1.19 |
| 2021 | -0.05 | 0.94 | 0.38 | 0.94 | 0.38 | 0.63 | 0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.43

- Top 1% of name-days: 80% of the gross P&L (13% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 1.56% against 1.57%).
- Against the market: long side 1.94% a year (Sharpe 0.69), short side -0.38% (Sharpe -0.13; positive = its names lagged the market); long share 125%. Raw: long 9.83%, short -8.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -24% | -0.37% | -0.25 | 0.22 |
| mid | 24% | 0.38% | 0.21 | 0.31 |
| high | 99% | 1.56% | 0.56 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLEX@2004-01-02 | FLEX | 0.229% | 14.6% | 1864 |
| QDEL@2004-01-02 | QDEL | 0.164% | 10.4% | 627 |
| VRTS@2009-01-02 | VRTS | -0.152% | -9.7% | 1507 |
| EBAY@2004-01-02 | EBAY | 0.136% | 8.7% | 1314 |
| QCOM@2004-01-02 | QCOM | 0.135% | 8.6% | 1401 |
| HTI@2004-11-01 | HALO | -0.129% | -8.2% | 399 |
| VSI@2009-10-28 | VSI | -0.125% | -8.0% | 400 |
| GTLS@2006-07-26 | GTLS | -0.101% | -6.4% | 63 |
| AAWW@2006-05-31 | AAWW | -0.098% | -6.3% | 1634 |
| CFR@2004-01-02 | CFR | 0.098% | 6.2% | 1329 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-04-10 | PAY@2005-04-29 | PAY | 0.01333 | 51.9% | 0.6914% | 4.4% |  |
| 2015-02-11 | PIR@2004-01-02 | PIR | 0.02588 | -24.3% | -0.6298% | -4.0% |  |
| 2021-06-18 | CAP@2007-05-16 | CAI | -0.01282 | 46.9% | -0.6011% | -3.8% |  |
| 2020-03-16 | EXTN@2015-11-04 | EXTN | 0.01533 | -35.2% | -0.5391% | -3.4% |  |
| 2020-03-24 | LCC@2005-09-27 | AAL | 0.01465 | 35.8% | 0.5244% | 3.3% |  |
| 2020-11-06 | HTI@2004-11-01 | HALO | -0.03465 | 14.5% | -0.5021% | -3.2% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.00838 | 59.8% | 0.5009% | 3.2% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00887 | 55.7% | 0.4938% | 3.1% |  |
| 2020-10-12 | DDS@2004-01-02 | DDS | 0.01776 | 27.0% | 0.4798% | 3.1% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | -0.01140 | 37.8% | -0.4307% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.08 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **56,576**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
