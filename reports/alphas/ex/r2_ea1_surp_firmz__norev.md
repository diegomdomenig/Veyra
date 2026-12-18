# r2_ea1_surp_firmz__norev

EA1 main score on releases with no revenue consensus (catalogue: stronger there).

Family EA, catalogue idea EA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.33 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.27 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 118% / 17% / 100% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 1.66 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 6% |
| event IC (scored names only), mean / t-stat | 0.0049 / 1.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.89 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | -2.08 |
| annual return, net of 5 bps | 1.51% |
| daily turnover | 11.6% |
| cost-model cost a year | 27.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.23% / -0.07% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.15 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.29 | 0.15 |
| residual Sharpe after momentum and reversal | 0.33 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.14 |
| rank IC x 100 | 0.09 | 0.06 |
| IC t-stat | 1.66 | 1.18 |
| P&L t-stat, gross, unsmoothed | 0.89 | 0.49 |
| Sharpe, gross, best-net half-life | 0.29 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.02 |
| best-net half-life | 0 | 0 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.29 | **0.33** | -0.06 | -0.12 | 0.00 |
| unsmoothed (h0) | 0.29 | 0.33 | -0.06 | -0.12 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.01 | -0.04 | 0.02 | -0.03 | -0.03 | -0.03 | 0.05 | -0.00 | -0.00 | -0.01 | -0.00 | 0.01 | 0.05 | -0.02 | 0.01 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.14 | 0.29 | 1.51% | 1.46% | 11.6% |
| 2 | 0.06 | 0.17 | 0.71% | 1.08% | 8.6% |
| 5 | -0.04 | 0.06 | -0.45% | 0.93% | 7.4% |
| 10 | -0.07 | 0.01 | -0.88% | 0.81% | 6.4% |
| 20 | -0.10 | -0.01 | -1.01% | 0.66% | 5.2% |
| 40 | -0.11 | -0.03 | -1.14% | 0.58% | 4.6% |
| 60 | -0.18 | -0.10 | -1.72% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.06 | 0.07 | 0.08 | 0.11 | 0.08 | 0.05 | 0.02 | 0.01 | 0.04 | 0.04 | 0.03 | 0.03 | 0.04 | -0.01 | -0.01 | 0.00 | -0.01 | 0.00 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 0.07 | -0.16 | 0.07 | -0.16 | 0.07 | -0.16 |
| 2013 | 0.26 | 0.70 | 0.21 | 0.70 | 0.21 | 0.70 | 0.21 |
| 2014 | 0.28 | 1.20 | 0.95 | 1.20 | 0.95 | 1.20 | 0.95 |
| 2015 | 0.15 | 0.02 | -0.16 | 0.02 | -0.16 | 0.02 | -0.16 |
| 2016 | 0.02 | 0.06 | -0.05 | 0.06 | -0.05 | 0.06 | -0.05 |
| 2017 | 0.13 | 2.01 | 1.90 | 2.01 | 1.90 | 2.01 | 1.90 |
| 2018 | -0.07 | -0.36 | -0.50 | -0.36 | -0.50 | -0.36 | -0.50 |
| 2019 | 0.01 | -0.25 | -0.38 | -0.25 | -0.38 | -0.25 | -0.38 |
| 2020 | 0.12 | 0.36 | 0.21 | 0.36 | 0.21 | 0.36 | 0.21 |
| 2021 | -0.17 | -0.93 | -1.07 | -0.93 | -1.07 | -0.93 | -1.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.29

- Top 1% of name-days: 118% of the gross P&L (17% of the absolute contributions); top 10 names: 100%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 2.53% against 3.13%).
- Against the market: long side 3.23% a year (Sharpe 0.33), short side -0.07% (Sharpe -0.01; positive = its names lagged the market); long share 102%. Raw: long 8.99%, short -5.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 1.92% | 0.24 | 0.30 |
| mid | -18% | -0.55% | -0.06 | 0.26 |
| high | 56% | 1.76% | 0.50 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 2.422% | 77.4% | 538 |
| AXSM@2015-11-19 | AXSM | -1.570% | -50.2% | 468 |
| INSM@2004-01-02 | INSM | -0.874% | -27.9% | 596 |
| MRTX@2013-07-15 | MRTX | 0.723% | 23.1% | 233 |
| DCPH@2017-09-28 | DCPH | 0.627% | 20.1% | 126 |
| MCF@2004-01-02 | MCF | 0.617% | 19.7% | 117 |
| AERI@2013-10-25 | AERI | 0.615% | 19.7% | 550 |
| ALDR@2014-05-08 | ALDR | 0.601% | 19.2% | 432 |
| AVXS@2016-02-11 |  | -0.592% | -18.9% | 197 |
| CLVS@2011-11-16 | CLVS | 0.547% | 17.5% | 570 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.10367 | -73.9% | 7.6606% | 24.5% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | 0.07762 | 79.9% | 6.2056% | 19.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.08751 | 70.5% | -6.1736% | -19.8% |  |
| 2017-05-22 | PBYI@2012-10-19 | PBYI | 0.14804 | 39.2% | 5.7961% | 18.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.04748 | 119.6% | -5.6785% | -18.2% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.05743 | 83.9% | 4.8178% | 15.4% |  |
| 2016-06-06 | MRTX@2013-07-15 | MRTX | -0.10302 | -44.4% | 4.5757% | 14.6% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | 0.06800 | -60.6% | -4.1194% | -13.2% |  |
| 2018-09-06 | LBIO@2015-02-26 | IOVA | -0.16579 | -24.8% | 4.1081% | 13.2% |  |
| 2016-03-28 | ALDR@2014-05-08 | ALDR | -0.07874 | 49.6% | -3.9049% | -12.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.07 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **12,952**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
