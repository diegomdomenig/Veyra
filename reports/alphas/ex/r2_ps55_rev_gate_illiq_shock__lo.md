# r2_ps55_rev_gate_illiq_shock__lo

-Z_3 only in the bottom third of I (liquidity just improved).

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.01 / -0.23 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.67 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 102% / 16% / -5% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.55 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0012 / -0.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.33 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.65 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -1.15 |
| annual return, net of 5 bps | -0.65% |
| daily turnover | 13.5% |
| cost-model cost a year | 4.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 0.62% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.43 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.50 | 0.41 |
| residual Sharpe after momentum and reversal | 0.01 | -0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.47 |
| rank IC x 100 | -0.05 | 0.03 |
| IC t-stat | -0.55 | 0.30 |
| P&L t-stat, gross, unsmoothed | 1.33 | 1.21 |
| Sharpe, gross, best-net half-life | 0.42 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.23 |
| best-net half-life | 20 | 20 |
| style R² | 0.57 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.60 | **0.01** | -0.09 | 0.69 | 0.71 |
| unsmoothed (h0) | 0.50 | -0.23 | -0.00 | 0.80 | 0.66 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.34 | -0.02 | -0.09 | 0.05 | 0.22 | -0.42 | -0.51 | -0.11 | -0.31 | 0.19 | 0.30 | 0.22 | 0.22 | -0.08 | 0.57 | -1.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.01 | 0.50 | -10.97% | 12.55% | 99.6% |
| 2 | -1.30 | 0.57 | -4.38% | 6.07% | 48.1% |
| 5 | -0.65 | 0.60 | -2.03% | 3.67% | 29.2% |
| 10 | -0.31 | 0.59 | -0.94% | 2.47% | 19.6% |
| 20 | -0.21 | 0.42 | -0.65% | 1.71% | 13.5% |
| 40 | -0.28 | 0.18 | -0.92% | 1.26% | 10.0% |
| 60 | -0.34 | 0.04 | -1.19% | 1.10% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.05 | -0.10 | -0.06 | -0.02 | 0.01 | -0.07 | -0.04 | -0.04 | 0.03 | 0.14 | 0.10 | 0.00 | -0.02 | -0.10 | -0.01 | -0.03 | 0.05 | -0.08 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.00 | 0.42 | -1.73 | 1.53 | -5.00 | 1.14 | 0.28 |
| 2013 | -0.13 | 0.55 | -2.03 | 0.64 | -6.22 | 0.11 | -1.04 |
| 2014 | -0.09 | -0.56 | -2.13 | -0.34 | -5.31 | -1.01 | -1.73 |
| 2015 | 0.17 | 0.18 | -1.58 | 0.40 | -4.48 | -0.43 | -1.13 |
| 2016 | -0.48 | 0.17 | -1.68 | -0.27 | -5.47 | 0.75 | -0.17 |
| 2017 | 0.13 | 1.18 | -0.91 | 0.16 | -5.62 | 0.79 | -0.13 |
| 2018 | 0.08 | 0.54 | -1.43 | 0.71 | -4.53 | -0.07 | -0.92 |
| 2019 | -0.49 | 0.46 | -1.30 | -1.30 | -6.10 | 1.55 | 0.68 |
| 2020 | 0.42 | 1.28 | 0.71 | 1.84 | 0.23 | 0.69 | 0.37 |
| 2021 | -0.11 | 1.22 | 0.17 | 0.23 | -2.49 | 0.93 | 0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.60

- Top 1% of name-days: 102% of the gross P&L (16% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 2.03% against 1.89%).
- Against the market: long side 0.72% a year (Sharpe 0.48), short side 1.17% (Sharpe 0.55; positive = its names lagged the market); long share 38%. Raw: long 8.59%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.08% | 0.07 | 0.34 |
| mid | 49% | 0.93% | 0.66 | 0.34 |
| high | 46% | 0.88% | 0.66 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.072% | -3.8% | 2014 |
| INHX@2004-06-04 |  | 0.055% | 2.9% | 40 |
| ITCI@2014-01-31 | ITCI | -0.038% | -2.0% | 1595 |
| AVII@2004-01-02 | SRPT | -0.038% | -2.0% | 2328 |
| TXMD@2013-04-23 | TXMD | 0.036% | 1.9% | 714 |
| HA@2004-01-02 | HA | -0.034% | -1.8% | 2370 |
| AKS@2004-01-02 | AKS | -0.033% | -1.8% | 871 |
| INSM@2004-01-02 | INSM | 0.033% | 1.8% | 2046 |
| ZONA@2004-01-02 | RPRX | -0.033% | -1.8% | 674 |
| SPPI@2004-01-02 | SPPI | 0.033% | 1.8% | 1592 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00261 | 281.1% | -0.7324% | -3.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00370 | 140.1% | 0.5187% | 2.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00192 | 199.7% | -0.3835% | -2.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00154 | 193.5% | -0.2987% | -1.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00171 | 130.4% | 0.2236% | 1.2% |  |
| 2019-12-03 | CLVS@2011-11-16 | CLVS | -0.00676 | -29.0% | 0.1959% | 1.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00218 | 85.8% | -0.1868% | -1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00181 | 95.2% | -0.1727% | -0.9% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.00328 | -52.4% | -0.1719% | -0.9% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00194 | 87.0% | 0.1690% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.50

- Top 1% of name-days: 83% of the gross P&L (12% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.79% against 1.83%).
- Against the market: long side 0.18% a year (Sharpe 0.09), short side 1.66% (Sharpe 0.62; positive = its names lagged the market); long share 10%. Raw: long 8.06%, short -6.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.42% | 0.29 | 0.35 |
| mid | 50% | 0.92% | 0.52 | 0.34 |
| high | 27% | 0.49% | 0.32 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.064% | 3.5% | 522 |
| PBYI@2012-10-19 | PBYI | 0.055% | 3.0% | 614 |
| UNFI@2004-01-02 | UNFI | -0.054% | -2.9% | 840 |
| ICPT@2012-10-11 | ICPT | -0.053% | -2.9% | 665 |
| AVAN@2008-04-07 | CLDX | -0.053% | -2.9% | 328 |
| SNTA@2007-02-06 | MDGL | -0.050% | -2.7% | 452 |
| SGMS@2004-01-02 | SGMS | -0.049% | -2.7% | 923 |
| GDP@2004-01-02 | GDP | -0.047% | -2.6% | 239 |
| CTRN@2005-05-18 | CTRN | -0.046% | -2.5% | 915 |
| HZNP@2011-07-28 | HZNP | 0.046% | 2.5% | 740 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00200 | 295.4% | 0.5912% | 3.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00279 | 193.5% | 0.5389% | 2.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00147 | 281.1% | -0.4122% | -2.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00291 | 140.1% | 0.4077% | 2.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00290 | 99.8% | 0.2892% | 1.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00301 | 95.2% | -0.2862% | -1.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00320 | -87.3% | -0.2790% | -1.5% | yes |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00243 | 112.4% | -0.2730% | -1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00118 | 199.7% | -0.2358% | -1.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00277 | -84.5% | 0.2343% | 1.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | 0.01 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **57,654**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
