# r2_fc3_fund_breadth__line8

Diagnostic: signal 8 alone as a magnitude (G4(revenue) - G4(receivables)), state from t_Q.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.40 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.40 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -6% / 12% / 29% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.15 |
| IC t-stat (Newey-West, 10 lags) | 3.64 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 3.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.41% / 0.05% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 55% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.46 | 0.44 |
| residual Sharpe after momentum and reversal | 0.40 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.38 |
| rank IC x 100 | 0.23 | 0.26 |
| IC t-stat | 3.64 | 3.79 |
| P&L t-stat, gross, unsmoothed | 1.44 | 1.36 |
| Sharpe, gross, best-net half-life | 0.32 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.46 | **0.40** | 0.06 | 0.00 | 0.03 |
| unsmoothed (h0) | 0.46 | 0.40 | 0.06 | 0.00 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.06 | -0.04 | -0.00 | -0.02 | -0.02 | 0.17 | 0.01 | -0.04 | 0.06 | -0.02 | -0.03 | 0.03 | 0.02 | 0.10 | 0.07 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.46 | -0.11% | 0.53% | 4.2% |
| 2 | -0.20 | 0.28 | -0.29% | 0.45% | 3.6% |
| 5 | -0.25 | 0.20 | -0.37% | 0.42% | 3.3% |
| 10 | -0.24 | 0.20 | -0.35% | 0.40% | 3.2% |
| 20 | -0.20 | 0.22 | -0.30% | 0.37% | 3.0% |
| 40 | -0.15 | 0.25 | -0.22% | 0.34% | 2.7% |
| 60 | -0.07 | 0.32 | -0.10% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.20 | 0.17 | 0.17 | 0.16 | 0.15 | 0.15 | 0.15 | 0.15 | 0.14 | 0.14 | 0.12 | 0.13 | 0.13 | 0.11 | 0.09 | 0.10 | 0.10 | 0.09 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.57 | 2.51 | 1.86 | 2.51 | 1.86 | 1.49 | 1.06 |
| 2013 | 0.62 | 1.86 | 1.27 | 1.86 | 1.27 | 1.88 | 1.45 |
| 2014 | 0.21 | 1.80 | 1.25 | 1.80 | 1.25 | 1.79 | 1.38 |
| 2015 | -0.01 | -2.20 | -2.73 | -2.20 | -2.73 | -0.46 | -0.83 |
| 2016 | 0.35 | 0.34 | -0.16 | 0.34 | -0.16 | -0.62 | -0.99 |
| 2017 | 0.52 | 1.97 | 1.47 | 1.97 | 1.47 | 0.53 | 0.20 |
| 2018 | 0.26 | -0.50 | -1.07 | -0.50 | -1.07 | -1.06 | -1.48 |
| 2019 | -0.11 | 0.36 | -0.19 | 0.36 | -0.19 | -0.76 | -1.17 |
| 2020 | -0.13 | -1.47 | -1.94 | -1.47 | -1.94 | -0.56 | -0.91 |
| 2021 | 0.04 | 0.86 | 0.35 | 0.86 | 0.35 | 1.71 | 1.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.46

- Top 1% of name-days: -6% of the gross P&L (12% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.55% against 0.67%).
- Against the market: long side 0.71% a year (Sharpe 0.43), short side -0.05% (Sharpe -0.03; positive = its names lagged the market); long share 108%. Raw: long 8.58%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.03% | 0.03 | 0.34 |
| mid | 66% | 0.44% | 0.47 | 0.33 |
| high | 30% | 0.20% | 0.26 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WLL@2004-01-02 | WLL | 0.069% | 10.3% | 1985 |
| LPSN@2004-01-02 | LPSN | -0.060% | -8.9% | 2404 |
| NTLA@2016-05-06 | NTLA | 0.053% | 7.9% | 860 |
| ITMN@2004-01-02 |  | -0.048% | -7.2% | 568 |
| NKTR@2004-01-02 | NKTR | 0.048% | 7.2% | 2476 |
| EDMC@2009-10-02 | EDMC | 0.046% | 6.9% | 147 |
| Z@2011-07-20 | Z | 0.046% | 6.8% | 2172 |
| ESI@2004-01-02 | ESI | 0.044% | 6.6% | 691 |
| REGN@2004-01-02 | REGN | -0.043% | -6.5% | 2517 |
| MNK@2013-07-01 | MNK | 0.043% | 6.4% | 1275 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00187 | 230.9% | 0.4307% | 6.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00204 | 172.2% | 0.3511% | 5.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00183 | 151.2% | 0.2761% | 4.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00163 | 168.1% | -0.2740% | -4.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00147 | 170.8% | -0.2513% | -3.8% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00232 | 87.0% | 0.2023% | 3.0% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00231 | 86.9% | 0.2005% | 3.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00207 | -92.8% | 0.1920% | 2.9% | yes |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00211 | -81.4% | -0.1717% | -2.6% | yes |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00180 | 95.1% | -0.1710% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.31 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **21,814**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
