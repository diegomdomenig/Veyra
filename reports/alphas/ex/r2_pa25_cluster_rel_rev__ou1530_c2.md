# r2_pa25_cluster_rel_rev__ou1530_c2

PA25 (a) with clusters cut to n / 2 and the 15:30 gap of day t.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.49** |
| Sharpe, gross, unsmoothed | 1.49 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.33 / 1.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.53 / 1.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 11% / 9% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.38 |
| IC t-stat (Newey-West, 10 lags) | 3.51 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 3.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.95 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.84 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.43% / 0.53% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 53% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.49 | 1.23 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.49 | 1.23 |
| residual Sharpe after momentum and reversal | 1.33 | 1.09 |
| Sharpe, gross, returns clipped at ±30% | 1.53 | 1.26 |
| rank IC x 100 | 0.33 | 0.31 |
| IC t-stat | 3.51 | 3.15 |
| P&L t-stat, gross, unsmoothed | 3.95 | 3.48 |
| Sharpe, gross, best-net half-life | 0.59 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.02 |
| best-net half-life | 40 | 40 |
| style R² | 0.47 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.49 | **1.33** | -0.02 | 0.35 | 0.46 |
| unsmoothed (h0) | 1.49 | 1.33 | -0.02 | 0.35 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.23 | -0.02 | -0.09 | 0.04 | 0.17 | -0.57 | -0.21 | -0.17 | -0.30 | 0.24 | 0.26 | 0.17 | 0.18 | -0.13 | 0.47 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.84 | 1.49 | -3.55% | 6.18% | 49.1% |
| 2 | -0.18 | 1.35 | -0.33% | 2.58% | 20.4% |
| 5 | -0.04 | 1.17 | -0.06% | 1.75% | 13.9% |
| 10 | -0.09 | 0.91 | -0.14% | 1.31% | 10.4% |
| 20 | 0.00 | 0.76 | 0.01% | 0.90% | 7.2% |
| 40 | 0.04 | 0.59 | 0.07% | 0.65% | 5.1% |
| 60 | -0.14 | 0.34 | -0.23% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.12 | 0.09 | 0.11 | 0.06 | 0.03 | 0.05 | 0.04 | 0.03 | 0.00 | 0.01 | 0.02 | 0.04 | -0.02 | -0.03 | 0.00 | 0.03 | -0.05 | -0.06 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 2.72 | -2.83 | 2.72 | -2.83 | 2.34 | 1.70 |
| 2013 | 0.62 | 2.55 | -3.87 | 2.55 | -3.87 | -0.15 | -0.89 |
| 2014 | 0.34 | 1.17 | -3.50 | 1.17 | -3.50 | -0.23 | -0.83 |
| 2015 | 0.43 | 1.27 | -3.66 | 1.27 | -3.66 | -1.33 | -1.87 |
| 2016 | 0.49 | 1.15 | -2.89 | 1.15 | -2.89 | 2.16 | 1.47 |
| 2017 | 0.48 | 3.54 | -2.08 | 3.54 | -2.08 | 0.04 | -0.62 |
| 2018 | -0.14 | 0.97 | -3.66 | 0.97 | -3.66 | 0.10 | -0.50 |
| 2019 | 0.09 | 0.21 | -4.00 | 0.21 | -4.00 | 1.40 | 0.77 |
| 2020 | 0.47 | 2.40 | 0.90 | 2.40 | 0.90 | 1.32 | 0.98 |
| 2021 | 0.13 | 0.89 | -2.22 | 0.89 | -2.22 | 0.09 | -0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.49

- Top 1% of name-days: 50% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.53 (return a year 2.88% against 2.88%).
- Against the market: long side 1.41% a year (Sharpe 1.11), short side 1.47% (Sharpe 1.18; positive = its names lagged the market); long share 49%. Raw: long 9.30%, short -6.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.99% | 1.04 | 0.29 |
| mid | 42% | 1.20% | 1.13 | 0.33 |
| high | 24% | 0.69% | 0.83 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SEDG@2015-03-26 | SEDG | 0.050% | 1.7% | 1104 |
| WYNw@2006-07-19 | TNL | 0.048% | 1.7% | 1735 |
| BE@2018-07-25 | BE | 0.046% | 1.6% | 369 |
| HRIw@2016-06-20 | HRI | 0.041% | 1.4% | 899 |
| URI@2004-01-02 | URI | 0.040% | 1.4% | 1820 |
| UAUA@2006-02-02 | UAL | 0.037% | 1.3% | 1878 |
| Z@2011-07-20 | Z | -0.036% | -1.2% | 1168 |
| IHP@2004-01-02 | DIN | 0.035% | 1.2% | 1209 |
| PATK@2004-01-02 | PATK | 0.034% | 1.2% | 985 |
| VSTO@2015-02-10 | VSTO | -0.032% | -1.1% | 878 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00154 | 145.0% | 0.2229% | 0.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00217 | 98.0% | 0.2125% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00140 | 130.4% | 0.1828% | 0.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00193 | 87.7% | -0.1693% | -0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00097 | 170.8% | 0.1662% | 0.6% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | -0.00230 | 67.1% | -0.1545% | -0.5% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00172 | 84.4% | -0.1451% | -0.5% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00176 | -78.8% | 0.1386% | 0.5% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00214 | 60.8% | 0.1300% | 0.5% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00120 | 106.0% | -0.1271% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.38 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **47,686**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
