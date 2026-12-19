# r2_pa57_ll_big_small_ind__mcap_mkt

PA57 (ON-t) with leaders chosen by market capitalisation at t-1, market + style.

Family PX-A, catalogue idea PA57; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.11** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.20 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.13 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 150% / 11% / 5% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.59 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.79 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.25 |
| Sharpe, net, traded one session later | -0.81 |
| Sharpe, net of the cost model ($100M) | -3.10 |
| annual return, net of 5 bps | -1.89% |
| daily turnover | 14.9% |
| cost-model cost a year | 7.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / -0.57% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 56% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.94.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.11 | 0.06 |
| residual Sharpe after momentum and reversal | 0.20 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | 0.07 |
| rank IC x 100 | 0.06 | 0.06 |
| IC t-stat | 0.59 | 0.48 |
| P&L t-stat, gross, unsmoothed | 0.39 | 0.19 |
| Sharpe, gross, best-net half-life | 0.10 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.79 | -0.76 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.11 | **0.20** | -0.03 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.11 | 0.20 | -0.03 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.11 | 0.11 | 0.05 | -0.04 | -0.02 | 0.30 | 0.16 | 0.17 | 0.08 | -0.18 | -0.18 | -0.17 | -0.14 | 0.14 | 0.15 | -0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.25 | 0.11 | -14.46% | 14.47% | 114.9% |
| 2 | -3.97 | -0.00 | -9.65% | 9.40% | 74.6% |
| 5 | -2.77 | -0.10 | -6.83% | 6.34% | 50.3% |
| 10 | -2.06 | -0.13 | -5.07% | 4.51% | 35.8% |
| 20 | -1.48 | -0.06 | -3.57% | 3.17% | 25.1% |
| 40 | -1.03 | 0.02 | -2.45% | 2.24% | 17.8% |
| 60 | -0.79 | 0.10 | -1.89% | 1.88% | 14.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | -0.03 | 0.01 | 0.15 | -0.16 | -0.07 | 0.01 | -0.06 | 0.01 | 0.13 | 0.19 | -0.09 | -0.20 | 0.09 | 0.04 | -0.03 | -0.08 | -0.13 | -0.06 | -0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 0.32 | -8.50 | 0.32 | -8.50 | 1.49 | 0.13 |
| 2013 | -0.46 | -1.56 | -13.25 | -1.56 | -13.25 | 0.95 | -0.59 |
| 2014 | 0.11 | -0.13 | -8.76 | -0.13 | -8.76 | -0.80 | -1.59 |
| 2015 | -0.07 | -0.23 | -7.90 | -0.23 | -7.90 | -1.02 | -1.99 |
| 2016 | -0.27 | -1.51 | -7.86 | -1.51 | -7.86 | -0.68 | -1.78 |
| 2017 | -0.16 | -0.79 | -8.88 | -0.79 | -8.88 | 0.38 | -0.56 |
| 2018 | -0.11 | -1.25 | -9.00 | -1.25 | -9.00 | 0.21 | -0.74 |
| 2019 | 0.40 | 0.83 | -6.04 | 0.83 | -6.04 | 0.35 | -0.31 |
| 2020 | 0.61 | 1.46 | -1.71 | 1.46 | -1.71 | 0.12 | -0.40 |
| 2021 | 0.48 | 1.61 | -5.29 | 1.61 | -5.29 | 0.30 | -0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.11

- Top 1% of name-days: 150% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.29% against 0.26%).
- Against the market: long side 0.64% a year (Sharpe 0.35), short side -0.39% (Sharpe -0.21; positive = its names lagged the market); long share 252%. Raw: long 8.52%, short -8.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 169% | 0.44% | 0.31 | 0.48 |
| mid | -36% | -0.09% | -0.08 | 0.41 |
| high | -33% | -0.09% | -0.13 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DDS@2004-01-02 | DDS | -0.047% | -17.9% | 2517 |
| SGMO@2004-01-02 | SGMO | 0.046% | 17.8% | 1636 |
| FOLD@2007-05-31 | FOLD | 0.046% | 17.5% | 1648 |
| RRGB@2004-01-02 | RRGB | 0.043% | 16.5% | 2485 |
| NTGR@2004-01-02 | NTGR | 0.040% | 15.5% | 2488 |
| NTLA@2016-05-06 | NTLA | 0.040% | 15.2% | 792 |
| HRTX@2014-01-23 | HRTX | -0.039% | -15.0% | 1489 |
| AAWW@2006-05-31 | AAWW | -0.039% | -14.9% | 2493 |
| RDUS@2014-06-06 | RDUS | -0.039% | -14.8% | 1533 |
| NVRO@2014-11-06 | NVRO | -0.039% | -14.8% | 1425 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00155 | 295.4% | -0.4569% | -17.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00180 | 193.5% | 0.3492% | 13.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00191 | 146.0% | 0.2786% | 10.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00147 | 130.4% | -0.1917% | -7.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00203 | -92.8% | -0.1884% | -7.3% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00156 | 119.6% | -0.1866% | -7.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00105 | 168.1% | -0.1759% | -6.8% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00189 | 86.9% | -0.1642% | -6.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00141 | 112.4% | -0.1582% | -6.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00119 | 130.0% | 0.1544% | 5.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | -0.06 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **85,976**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
