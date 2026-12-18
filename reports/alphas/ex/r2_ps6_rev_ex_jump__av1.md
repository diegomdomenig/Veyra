# r2_ps6_rev_ex_jump__av1

PS6 main with the volume condition av > 1.0 (2.7x norm).

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.54 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.93 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.06 |
| IC t-stat (Newey-West, 10 lags) | 0.17 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.20 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.47 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.18% |
| daily turnover | 13.3% |
| cost-model cost a year | 4.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.10% / 0.66% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.74 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.91 | 0.74 |
| residual Sharpe after momentum and reversal | 0.54 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.75 |
| rank IC x 100 | 0.02 | 0.13 |
| IC t-stat | 0.17 | 0.68 |
| P&L t-stat, gross, unsmoothed | 2.20 | 1.86 |
| Sharpe, gross, best-net half-life | 0.50 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.55 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.91 | **0.54** | 0.02 | 0.83 | 0.93 |
| unsmoothed (h0) | 0.91 | 0.54 | 0.02 | 0.83 | 0.93 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.34 | 0.01 | -0.12 | 0.07 | 0.24 | -0.41 | -0.49 | -0.14 | -0.30 | 0.21 | 0.30 | 0.22 | 0.22 | -0.09 | 0.55 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.47 | 0.91 | -4.73% | 7.39% | 58.6% |
| 2 | -0.53 | 0.83 | -1.73% | 4.17% | 33.1% |
| 5 | -0.22 | 0.76 | -0.73% | 2.99% | 23.8% |
| 10 | -0.05 | 0.69 | -0.17% | 2.26% | 17.9% |
| 20 | -0.05 | 0.50 | -0.18% | 1.68% | 13.3% |
| 40 | -0.14 | 0.27 | -0.53% | 1.26% | 10.0% |
| 60 | -0.21 | 0.14 | -0.81% | 1.08% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.06 | 0.02 | -0.05 | -0.08 | -0.09 | -0.06 | -0.01 | 0.03 | 0.12 | 0.07 | 0.03 | -0.02 | -0.06 | -0.07 | -0.06 | -0.14 | -0.15 | -0.15 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 2.37 | -2.80 | 2.37 | -2.80 | 1.99 | 1.09 |
| 2013 | 0.42 | 3.35 | -2.40 | 3.35 | -2.40 | 0.35 | -0.75 |
| 2014 | -0.20 | -0.42 | -4.14 | -0.42 | -4.14 | -1.04 | -1.71 |
| 2015 | -0.26 | 0.46 | -2.90 | 0.46 | -2.90 | -0.86 | -1.44 |
| 2016 | -0.57 | -0.75 | -4.20 | -0.75 | -4.20 | 1.18 | 0.37 |
| 2017 | 0.32 | 1.19 | -3.07 | 1.19 | -3.07 | 1.09 | 0.16 |
| 2018 | 0.09 | 0.87 | -3.01 | 0.87 | -3.01 | 0.09 | -0.71 |
| 2019 | -0.46 | -0.21 | -3.80 | -0.21 | -3.80 | 2.08 | 1.32 |
| 2020 | 0.62 | 2.15 | 1.13 | 2.15 | 1.13 | 0.56 | 0.30 |
| 2021 | 0.16 | 0.73 | -1.32 | 0.73 | -1.32 | 0.93 | 0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.91

- Top 1% of name-days: 64% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 2.90% against 2.91%).
- Against the market: long side 1.49% a year (Sharpe 0.87), short side 1.42% (Sharpe 0.89; positive = its names lagged the market); long share 51%. Raw: long 9.37%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.50% | 0.41 | 0.34 |
| mid | 45% | 1.31% | 0.99 | 0.34 |
| high | 38% | 1.10% | 0.82 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.040% | -1.4% | 588 |
| MGNX@2013-10-10 | MGNX | 0.034% | 1.2% | 1742 |
| GME@2004-01-02 | GME | -0.033% | -1.1% | 2285 |
| RETA@2016-05-26 | RETA | 0.031% | 1.1% | 837 |
| BWS@2004-01-02 | CAL | 0.030% | 1.0% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.028% | -1.0% | 2013 |
| HOLI@2008-08-01 | HOLI | 0.027% | 0.9% | 2390 |
| CHRS@2014-11-06 | CHRS | 0.026% | 0.9% | 1491 |
| GCO@2004-01-02 | GCO | 0.026% | 0.9% | 2517 |
| CLVS@2011-11-16 | CLVS | 0.024% | 0.8% | 1913 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00078 | 281.1% | -0.2186% | -0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00145 | 121.7% | -0.1769% | -0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00159 | 99.8% | -0.1587% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00090 | 171.6% | 0.1540% | 0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00094 | 140.1% | 0.1312% | 0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00062 | 199.7% | -0.1230% | -0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00125 | 95.2% | -0.1195% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00079 | 145.0% | 0.1142% | 0.4% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00181 | -61.9% | 0.1124% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00097 | 109.7% | 0.1063% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | 0.04 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **8,850**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
