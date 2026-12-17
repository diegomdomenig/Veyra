# r2_lc59_flow_twin_rev__w3_1530

As w3, plus today's close(t-1)->15:30 residual move for the stock and its twins.

Family LC, catalogue idea LC59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.32** |
| Sharpe, gross, unsmoothed | 1.32 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.13 / 1.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.40 / 1.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 34% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 1.31 |
| IC t-stat (Newey-West, 10 lags) | 3.14 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 3.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.43 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.75 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | 0.66% |
| daily turnover | 15.1% |
| cost-model cost a year | 4.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.59% / 1.23% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.32 | 1.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.32 | 1.07 |
| residual Sharpe after momentum and reversal | 1.13 | 0.88 |
| Sharpe, gross, returns clipped at ±30% | 1.40 | 1.14 |
| rank IC x 100 | 0.41 | 0.39 |
| IC t-stat | 3.14 | 2.85 |
| P&L t-stat, gross, unsmoothed | 3.43 | 2.97 |
| Sharpe, gross, best-net half-life | 0.94 | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.26 |
| best-net half-life | 20 | 20 |
| style R² | 0.60 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.32 | **1.13** | 0.01 | 0.56 | 0.54 |
| unsmoothed (h0) | 1.32 | 1.13 | 0.01 | 0.56 | 0.54 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.36 | -0.02 | -0.09 | 0.06 | 0.23 | -0.40 | -0.54 | -0.06 | -0.32 | 0.17 | 0.26 | 0.18 | 0.09 | -0.06 | 0.60 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.75 | 1.32 | -4.95% | 8.47% | 67.2% |
| 2 | -0.44 | 1.23 | -1.34% | 4.83% | 38.3% |
| 5 | 0.01 | 1.21 | 0.02% | 3.43% | 27.2% |
| 10 | 0.20 | 1.15 | 0.61% | 2.57% | 20.4% |
| 20 | 0.22 | 0.94 | 0.66% | 1.91% | 15.1% |
| 40 | 0.07 | 0.61 | 0.22% | 1.44% | 11.4% |
| 60 | -0.00 | 0.46 | -0.00% | 1.23% | 9.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.02 | -0.08 | -0.02 | -0.02 | 0.03 | 0.06 | -0.03 | 0.01 | 0.05 | 0.06 | 0.07 | -0.01 | -0.03 | 0.01 | -0.01 | -0.06 | -0.09 | -0.21 | -0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 3.06 | -2.86 | 3.06 | -2.86 | 2.95 | 1.89 |
| 2013 | 0.42 | 1.67 | -5.28 | 1.67 | -5.28 | 0.93 | -0.38 |
| 2014 | 0.23 | 1.56 | -3.86 | 1.56 | -3.86 | 0.43 | -0.71 |
| 2015 | 0.51 | 1.84 | -3.90 | 1.84 | -3.90 | -0.67 | -1.70 |
| 2016 | 0.44 | 2.32 | -2.59 | 2.32 | -2.59 | 1.50 | 0.48 |
| 2017 | 0.84 | 2.48 | -4.34 | 2.48 | -4.34 | -0.03 | -1.21 |
| 2018 | 0.58 | 2.71 | -2.62 | 2.71 | -2.62 | 0.23 | -0.70 |
| 2019 | -0.13 | -0.53 | -5.73 | -0.53 | -5.73 | 0.89 | -0.07 |
| 2020 | 0.64 | 1.64 | 0.39 | 1.64 | 0.39 | 1.47 | 1.14 |
| 2021 | 0.00 | 0.97 | -1.68 | 0.97 | -1.68 | 1.74 | 1.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.32

- Top 1% of name-days: 34% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.40 (return a year 3.79% against 3.76%).
- Against the market: long side 1.91% a year (Sharpe 1.21), short side 1.85% (Sharpe 1.25; positive = its names lagged the market); long share 51%. Raw: long 9.77%, short -6.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 1.74% | 1.51 | 0.34 |
| mid | 36% | 1.36% | 1.13 | 0.33 |
| high | 18% | 0.66% | 0.62 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.037% | 1.0% | 1176 |
| CWEI@2004-01-02 | CWEI | -0.030% | -0.8% | 1094 |
| W@2014-10-02 | W | -0.030% | -0.8% | 1494 |
| NAHC@2005-04-21 | HOLI | 0.028% | 0.7% | 2390 |
| UNFI@2004-01-02 | UNFI | -0.026% | -0.7% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.026% | -0.7% | 2517 |
| SABR@2014-04-17 | SABR | 0.026% | 0.7% | 1620 |
| OSTK@2004-01-02 | OSTK | -0.026% | -0.7% | 2145 |
| GCO@2004-01-02 | GCO | 0.025% | 0.7% | 2517 |
| MRNA@2018-12-07 | MRNA | -0.024% | -0.6% | 444 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00086 | 295.4% | 0.2550% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00105 | 145.0% | 0.1526% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00065 | 230.9% | -0.1493% | -0.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00112 | 130.0% | -0.1455% | -0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00116 | 121.7% | 0.1413% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00111 | 112.4% | -0.1250% | -0.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00091 | 130.4% | 0.1193% | 0.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00115 | 96.0% | -0.1108% | -0.3% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00121 | 89.7% | -0.1089% | -0.3% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00116 | 92.4% | -0.1068% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.36 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **450**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
