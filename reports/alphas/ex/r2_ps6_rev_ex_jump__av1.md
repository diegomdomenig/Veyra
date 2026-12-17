# r2_ps6_rev_ex_jump__av1

PS6 main with the volume condition av > 1.0 (2.7x norm).

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.56 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.91 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.25 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.16 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.48 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 13.3% |
| cost-model cost a year | 4.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.10% / 0.64% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.73 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.88 | 0.73 |
| residual Sharpe after momentum and reversal | 0.56 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.75 |
| rank IC x 100 | 0.04 | 0.15 |
| IC t-stat | 0.25 | 0.78 |
| P&L t-stat, gross, unsmoothed | 2.16 | 1.84 |
| Sharpe, gross, best-net half-life | 0.49 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.54 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.88 | **0.56** | 0.02 | 0.83 | 0.93 |
| unsmoothed (h0) | 0.88 | 0.56 | 0.02 | 0.83 | 0.93 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.34 | 0.02 | -0.12 | 0.06 | 0.21 | -0.42 | -0.49 | -0.16 | -0.28 | 0.19 | 0.30 | 0.22 | 0.09 | -0.11 | 0.54 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.48 | 0.88 | -4.79% | 7.39% | 58.7% |
| 2 | -0.55 | 0.80 | -1.81% | 4.17% | 33.1% |
| 5 | -0.23 | 0.74 | -0.78% | 3.00% | 23.8% |
| 10 | -0.06 | 0.68 | -0.20% | 2.26% | 17.9% |
| 20 | -0.06 | 0.49 | -0.20% | 1.68% | 13.3% |
| 40 | -0.16 | 0.24 | -0.59% | 1.26% | 10.0% |
| 60 | -0.23 | 0.11 | -0.90% | 1.09% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.07 | 0.02 | -0.05 | -0.08 | -0.09 | -0.07 | -0.02 | 0.03 | 0.12 | 0.06 | 0.04 | -0.02 | -0.06 | -0.07 | -0.04 | -0.14 | -0.15 | -0.15 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 2.08 | -3.02 | 2.08 | -3.02 | 1.81 | 0.93 |
| 2013 | 0.46 | 3.35 | -2.41 | 3.35 | -2.41 | 0.37 | -0.72 |
| 2014 | -0.17 | -0.43 | -4.15 | -0.43 | -4.15 | -1.11 | -1.77 |
| 2015 | -0.22 | 0.48 | -2.89 | 0.48 | -2.89 | -0.81 | -1.40 |
| 2016 | -0.47 | -0.63 | -4.08 | -0.63 | -4.08 | 1.24 | 0.43 |
| 2017 | 0.35 | 1.16 | -3.08 | 1.16 | -3.08 | 1.07 | 0.14 |
| 2018 | 0.06 | 0.82 | -3.06 | 0.82 | -3.06 | -0.11 | -0.89 |
| 2019 | -0.42 | -0.17 | -3.75 | -0.17 | -3.75 | 2.07 | 1.31 |
| 2020 | 0.61 | 2.12 | 1.10 | 2.12 | 1.10 | 0.57 | 0.32 |
| 2021 | 0.12 | 0.63 | -1.41 | 0.63 | -1.41 | 1.01 | 0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.88

- Top 1% of name-days: 63% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 2.87% against 2.85%).
- Against the market: long side 1.46% a year (Sharpe 0.84), short side 1.39% (Sharpe 0.87; positive = its names lagged the market); long share 51%. Raw: long 9.31%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.51% | 0.40 | 0.34 |
| mid | 44% | 1.24% | 0.95 | 0.34 |
| high | 39% | 1.10% | 0.82 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.040% | -1.4% | 588 |
| GME@2004-01-02 | GME | -0.032% | -1.1% | 2285 |
| RETA@2016-05-26 | RETA | 0.031% | 1.1% | 837 |
| MGNX@2013-10-10 | MGNX | 0.030% | 1.1% | 1742 |
| BWS@2004-01-02 | CAL | 0.030% | 1.0% | 2517 |
| CLVS@2011-11-16 | CLVS | 0.029% | 1.0% | 1913 |
| ICPT@2004-01-02 | ICPT | -0.029% | -1.0% | 2013 |
| NAHC@2005-04-21 | HOLI | 0.028% | 1.0% | 2390 |
| CHRS@2014-11-06 | CHRS | 0.027% | 0.9% | 1491 |
| NX@2004-01-02 | NX | 0.025% | 0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00081 | 281.1% | -0.2267% | -0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00144 | 121.7% | -0.1753% | -0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00159 | 99.8% | -0.1591% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00091 | 171.6% | 0.1566% | 0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00089 | 140.1% | 0.1248% | 0.4% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00054 | 229.0% | -0.1245% | -0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00128 | 95.2% | -0.1221% | -0.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00061 | 199.7% | -0.1212% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00078 | 145.0% | 0.1128% | 0.4% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00179 | -61.9% | 0.1106% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | 0.04 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **2,592**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
