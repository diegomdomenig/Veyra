# r2_fc8_profit_trend__cmb

Gross-profit slope where it exists, else the operating-income slope, each ranked (centred) within its own group (FC8 c).

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.25 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.36 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 22% / 13% / 42% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.21 |
| IC t-stat (Newey-West, 10 lags) | 3.62 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 3.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.37% / 0.22% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 71% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.38 | 0.12 |
| residual Sharpe after momentum and reversal | 0.25 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.10 |
| rank IC x 100 | 0.31 | 0.33 |
| IC t-stat | 3.62 | 3.59 |
| P&L t-stat, gross, unsmoothed | 1.11 | 0.34 |
| Sharpe, gross, best-net half-life | 0.37 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | -0.20 |
| best-net half-life | 60 | 2 |
| style R² | 0.15 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.38 | **0.25** | 0.15 | -0.00 | 0.16 |
| unsmoothed (h0) | 0.38 | 0.25 | 0.15 | -0.00 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.03 | -0.00 | 0.01 | 0.02 | -0.03 | 0.26 | 0.02 | 0.16 | 0.04 | -0.02 | -0.07 | 0.04 | -0.05 | 0.25 | 0.15 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.38 | -0.03% | 0.40% | 3.2% |
| 2 | -0.00 | 0.36 | -0.00% | 0.35% | 2.8% |
| 5 | -0.01 | 0.35 | -0.01% | 0.33% | 2.6% |
| 10 | -0.02 | 0.33 | -0.03% | 0.32% | 2.5% |
| 20 | -0.03 | 0.31 | -0.05% | 0.30% | 2.4% |
| 40 | -0.02 | 0.32 | -0.04% | 0.30% | 2.4% |
| 60 | 0.03 | 0.37 | 0.04% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.30 | 0.29 | 0.29 | 0.28 | 0.28 | 0.28 | 0.28 | 0.27 | 0.26 | 0.26 | 0.25 | 0.26 | 0.24 | 0.25 | 0.24 | 0.25 | 0.25 | 0.24 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.87 | 1.37 | 0.94 | 1.37 | 0.94 | 0.93 | 0.58 |
| 2013 | 0.11 | -0.05 | -0.57 | -0.05 | -0.57 | -0.15 | -0.58 |
| 2014 | 0.53 | 2.02 | 1.49 | 2.02 | 1.49 | 2.52 | 2.09 |
| 2015 | 0.92 | 1.72 | 1.28 | 1.72 | 1.28 | 2.02 | 1.66 |
| 2016 | 0.10 | -1.14 | -1.51 | -1.14 | -1.51 | -0.81 | -1.14 |
| 2017 | 0.69 | 0.48 | 0.12 | 0.48 | 0.12 | -0.15 | -0.45 |
| 2018 | -0.07 | -0.39 | -0.82 | -0.39 | -0.82 | -0.06 | -0.41 |
| 2019 | -0.28 | -0.00 | -0.47 | -0.00 | -0.47 | -0.23 | -0.63 |
| 2020 | -0.47 | -1.69 | -2.03 | -1.69 | -2.03 | -1.44 | -1.76 |
| 2021 | 0.66 | 2.27 | 1.93 | 2.27 | 1.93 | 1.65 | 1.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.38

- Top 1% of name-days: 22% of the gross P&L (13% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.58% against 0.63%).
- Against the market: long side 0.33% a year (Sharpe 0.19), short side 0.29% (Sharpe 0.18; positive = its names lagged the market); long share 53%. Raw: long 8.20%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.12% | 0.13 | 0.30 |
| mid | 60% | 0.37% | 0.40 | 0.33 |
| high | 22% | 0.14% | 0.16 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | -0.064% | -10.2% | 2364 |
| PTCT@2013-06-20 | PTCT | 0.061% | 9.7% | 1616 |
| TSRO@2012-06-28 |  | -0.053% | -8.5% | 1137 |
| FLGT@2016-09-29 | FLGT | 0.048% | 7.7% | 442 |
| LE@2014-04-07 | LE | 0.048% | 7.6% | 1653 |
| ANR@2005-02-15 | ANR | 0.047% | 7.5% | 564 |
| NVAX@2004-01-02 | NVAX | 0.044% | 7.1% | 985 |
| EXAS@2004-01-02 | EXAS | 0.044% | 7.0% | 2118 |
| NVCR@2015-10-02 | NVCR | 0.043% | 6.9% | 1051 |
| RUBI@2014-04-02 | MGNI | 0.042% | 6.7% | 795 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00618 | 55.4% | 0.3424% | 5.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00108 | 295.4% | 0.3192% | 5.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00146 | 171.6% | -0.2511% | -4.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00123 | 193.5% | -0.2371% | -3.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00142 | 151.2% | -0.2144% | -3.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00130 | 145.0% | 0.1883% | 3.0% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.00340 | 51.7% | 0.1756% | 2.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00134 | 130.0% | 0.1746% | 2.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00133 | 130.4% | 0.1731% | 2.8% |  |
| 2012-08-02 | ARO@2004-01-02 | ARO | -0.00522 | -32.8% | 0.1711% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.48 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **38,810**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
