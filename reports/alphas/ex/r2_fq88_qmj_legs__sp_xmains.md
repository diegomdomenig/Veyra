# r2_fq88_qmj_legs__sp_xmains

Doubt test: SAFE + PAY at equal FQ2 and FQ86 mains, rank residual.

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.09** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.44 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.09 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 169% / 12% / -160% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.79 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | -0.36% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / -0.36% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.58.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | -0.13 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.01 | -0.16 |
| residual Sharpe after momentum and reversal | 0.44 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | -0.04 |
| rank IC x 100 | 0.07 | 0.36 |
| IC t-stat | 0.79 | 2.60 |
| P&L t-stat, gross, unsmoothed | 0.01 | -0.44 |
| Sharpe, gross, best-net half-life | 0.09 | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.49 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.09 | **0.44** | -0.16 | -0.08 | 0.22 |
| unsmoothed (h0) | 0.01 | 0.28 | -0.18 | -0.03 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | 0.01 | -0.17 | -0.05 | 0.10 | -0.26 | -0.40 | 0.18 | -0.26 | -0.01 | 0.35 | 0.19 | 0.25 | -0.17 | -0.36 | 0.49 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | 0.01 | -0.65% | 0.41% | 3.3% |
| 2 | -0.34 | 0.00 | -0.57% | 0.32% | 2.6% |
| 5 | -0.33 | -0.01 | -0.56% | 0.30% | 2.3% |
| 10 | -0.31 | 0.01 | -0.52% | 0.28% | 2.2% |
| 20 | -0.28 | 0.03 | -0.47% | 0.27% | 2.1% |
| 40 | -0.24 | 0.06 | -0.40% | 0.26% | 2.0% |
| 60 | -0.22 | 0.09 | -0.36% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.07 | 0.07 | 0.07 | 0.08 | 0.07 | 0.08 | 0.08 | 0.08 | 0.07 | 0.07 | 0.08 | 0.08 | 0.08 | 0.08 | 0.09 | 0.10 | 0.10 | 0.11 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | -2.05 | -2.50 | -1.49 | -2.11 | -2.05 | -2.50 |
| 2013 | -0.44 | -3.02 | -3.47 | -2.93 | -3.51 | -3.02 | -3.47 |
| 2014 | 0.27 | 1.54 | 1.13 | 0.95 | 0.42 | 1.54 | 1.13 |
| 2015 | 0.00 | 0.65 | 0.32 | 0.39 | -0.02 | 0.65 | 0.32 |
| 2016 | 0.48 | 1.18 | 0.92 | 1.50 | 1.16 | 1.18 | 0.92 |
| 2017 | -0.33 | -1.41 | -1.75 | -1.68 | -2.11 | -1.41 | -1.75 |
| 2018 | 0.40 | 1.69 | 1.34 | 1.66 | 1.20 | 1.69 | 1.34 |
| 2019 | -0.13 | 0.11 | -0.27 | -0.02 | -0.49 | 0.11 | -0.27 |
| 2020 | -0.20 | -0.18 | -0.38 | -0.32 | -0.57 | -0.18 | -0.38 |
| 2021 | 0.45 | 1.35 | 0.98 | 0.96 | 0.52 | 1.35 | 0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.09

- Top 1% of name-days: 169% of the gross P&L (12% of the absolute contributions); top 10 names: -160%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.15% against 0.15%).
- Against the market: long side 0.50% a year (Sharpe 0.47), short side -0.36% (Sharpe -0.29; positive = its names lagged the market); long share 361%. Raw: long 8.37%, short -8.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 608% | 0.88% | 0.99 | 0.32 |
| mid | -378% | -0.55% | -0.56 | 0.33 |
| high | -130% | -0.19% | -0.23 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.083% | -57.0% | 2478 |
| DPZ@2004-07-13 | DPZ | -0.057% | -39.0% | 2477 |
| DXCM@2005-04-14 | DXCM | -0.052% | -35.6% | 2480 |
| HEES@2006-01-31 | HEES | 0.045% | 31.1% | 2307 |
| AMBA@2012-10-10 | AMBA | 0.045% | 31.1% | 2026 |
| UBNT@2011-10-14 | UI | -0.045% | -31.0% | 2307 |
| HBI@2006-09-06 | HBI | -0.044% | -30.4% | 2517 |
| MCO@2004-01-02 | MCO | -0.042% | -28.9% | 2517 |
| IBP@2014-02-13 | IBP | -0.040% | -27.7% | 1342 |
| EBIX@2004-01-02 | EBIX | 0.040% | 27.6% | 2465 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00148 | 130.4% | 0.1926% | 13.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00081 | 199.7% | 0.1616% | 11.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00055 | 281.1% | -0.1545% | -10.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00129 | 114.4% | -0.1472% | -10.2% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00198 | 71.9% | 0.1421% | 9.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00081 | 168.1% | -0.1362% | -9.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00104 | 124.5% | 0.1296% | 8.9% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00156 | 75.0% | 0.1171% | 8.1% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | 0.00181 | 58.6% | 0.1062% | 7.3% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00130 | 81.4% | -0.1054% | -7.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: 4190% of the gross P&L (12% of the absolute contributions); top 10 names: -2756%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.03% against 0.01%).
- Against the market: long side 0.40% a year (Sharpe 0.38), short side -0.39% (Sharpe -0.31; positive = its names lagged the market); long share 3878%. Raw: long 8.28%, short -8.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10092% | 0.86% | 0.93 | 0.32 |
| mid | -6081% | -0.52% | -0.52 | 0.33 |
| high | -3911% | -0.33% | -0.40 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.084% | -977.3% | 2420 |
| DPZ@2004-07-13 | DPZ | -0.057% | -661.7% | 2477 |
| DXCM@2005-04-14 | DXCM | -0.050% | -589.7% | 2413 |
| ENPH@2012-03-30 | ENPH | -0.049% | -576.5% | 989 |
| HEES@2006-01-31 | HEES | 0.049% | 569.1% | 2307 |
| UBNT@2011-10-14 | UI | -0.046% | -538.5% | 2307 |
| AMBA@2012-10-10 | AMBA | 0.041% | 476.7% | 2026 |
| AMZN@2004-01-02 | AMZN | -0.039% | -461.1% | 2517 |
| EBIX@2004-01-02 | EBIX | 0.039% | 453.6% | 2402 |
| HBI@2006-09-06 | HBI | -0.039% | -450.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00180 | 130.4% | 0.2348% | 274.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00140 | 114.4% | -0.1602% | -187.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00057 | 281.1% | -0.1589% | -186.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00091 | 168.1% | -0.1530% | -179.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00070 | 199.7% | 0.1397% | 163.4% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00160 | 75.0% | 0.1202% | 140.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00096 | 124.5% | 0.1199% | 140.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00137 | 87.0% | 0.1193% | 139.6% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00140 | 81.4% | -0.1142% | -133.6% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00155 | 71.9% | 0.1116% | 130.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | -0.00 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **86,046**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
