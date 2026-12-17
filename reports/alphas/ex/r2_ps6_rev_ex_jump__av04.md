# r2_ps6_rev_ex_jump__av04

PS6 main with the volume condition av > 0.4 (1.5x norm).

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.68 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.97 / 0.97 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 12% / 4% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.04 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.48 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.82 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 13.2% |
| cost-model cost a year | 4.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / 0.64% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.78 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.95 | 0.78 |
| residual Sharpe after momentum and reversal | 0.68 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.79 |
| rank IC x 100 | 0.00 | 0.12 |
| IC t-stat | 0.04 | 0.70 |
| P&L t-stat, gross, unsmoothed | 2.48 | 2.09 |
| Sharpe, gross, best-net half-life | 0.52 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.02 |
| best-net half-life | 20 | 20 |
| style R² | 0.52 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.95 | **0.68** | 0.01 | 0.68 | 0.87 |
| unsmoothed (h0) | 0.95 | 0.68 | 0.01 | 0.68 | 0.87 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.33 | 0.01 | -0.11 | 0.06 | 0.19 | -0.44 | -0.46 | -0.17 | -0.29 | 0.19 | 0.29 | 0.20 | 0.09 | -0.12 | 0.52 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.82 | 0.95 | -5.00% | 7.36% | 58.4% |
| 2 | -0.70 | 0.89 | -1.94% | 4.15% | 33.0% |
| 5 | -0.32 | 0.81 | -0.91% | 2.98% | 23.6% |
| 10 | -0.12 | 0.72 | -0.35% | 2.24% | 17.7% |
| 20 | -0.09 | 0.52 | -0.29% | 1.66% | 13.2% |
| 40 | -0.17 | 0.27 | -0.58% | 1.24% | 9.8% |
| 60 | -0.23 | 0.14 | -0.81% | 1.06% | 8.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | 0.06 | 0.03 | -0.05 | -0.07 | -0.09 | -0.09 | -0.05 | 0.01 | 0.10 | 0.06 | 0.05 | 0.02 | -0.04 | -0.06 | -0.06 | -0.14 | -0.17 | -0.18 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.00 | 1.90 | -3.40 | 1.90 | -3.40 | 1.67 | 0.74 |
| 2013 | 0.46 | 3.57 | -2.48 | 3.57 | -2.48 | 0.79 | -0.39 |
| 2014 | -0.11 | -0.34 | -4.74 | -0.34 | -4.74 | -0.89 | -1.69 |
| 2015 | -0.17 | 0.71 | -2.90 | 0.71 | -2.90 | -0.88 | -1.52 |
| 2016 | -0.56 | -0.72 | -4.56 | -0.72 | -4.56 | 1.23 | 0.35 |
| 2017 | 0.39 | 1.95 | -2.66 | 1.95 | -2.66 | 1.70 | 0.69 |
| 2018 | -0.04 | 0.49 | -3.66 | 0.49 | -3.66 | -0.41 | -1.27 |
| 2019 | -0.47 | -0.13 | -4.01 | -0.13 | -4.01 | 2.09 | 1.27 |
| 2020 | 0.44 | 2.24 | 0.97 | 2.24 | 0.97 | 0.50 | 0.21 |
| 2021 | 0.11 | 0.50 | -1.69 | 0.50 | -1.69 | 0.85 | 0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.95

- Top 1% of name-days: 65% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 2.58% against 2.61%).
- Against the market: long side 1.34% a year (Sharpe 0.92), short side 1.28% (Sharpe 0.91; positive = its names lagged the market); long share 51%. Raw: long 9.19%, short -6.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.49% | 0.42 | 0.33 |
| mid | 41% | 1.07% | 0.91 | 0.34 |
| high | 40% | 1.05% | 0.94 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.037% | -1.4% | 588 |
| MGNX@2013-10-10 | MGNX | 0.034% | 1.3% | 1742 |
| NAHC@2005-04-21 | HOLI | 0.034% | 1.3% | 2390 |
| ICPT@2004-01-02 | ICPT | -0.031% | -1.2% | 2013 |
| BWS@2004-01-02 | CAL | 0.030% | 1.2% | 2517 |
| CLVS@2011-11-16 | CLVS | 0.029% | 1.1% | 1913 |
| CHRS@2014-11-06 | CHRS | 0.029% | 1.1% | 1491 |
| GME@2004-01-02 | GME | -0.027% | -1.0% | 2285 |
| IPXL@2004-01-02 |  | 0.026% | 1.0% | 1598 |
| RETA@2016-05-26 | RETA | 0.026% | 1.0% | 837 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00078 | 281.1% | -0.2193% | -0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00142 | 121.7% | -0.1729% | -0.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00159 | 99.8% | -0.1588% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00092 | 171.6% | 0.1577% | 0.6% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00056 | 229.0% | -0.1284% | -0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00091 | 140.1% | 0.1275% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00129 | 95.2% | -0.1228% | -0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00058 | 199.7% | -0.1162% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00079 | 145.0% | 0.1140% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00099 | 109.7% | 0.1090% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.31 | 0.02 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **2,578**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
