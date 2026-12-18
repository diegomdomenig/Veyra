# r2_pa25_cluster_rel_rev__1530

(b) at size ~12 with the last 4 full sessions plus the partial day t to 15:30.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.52 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.98 / 0.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 2.03 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 2.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.46 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.56 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 18.1% |
| cost-model cost a year | 5.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.61% / 1.24% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.73 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.94 | 0.70 |
| residual Sharpe after momentum and reversal | 0.52 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.98 | 0.75 |
| rank IC x 100 | 0.28 | 0.27 |
| IC t-stat | 2.03 | 1.71 |
| P&L t-stat, gross, unsmoothed | 2.46 | 1.99 |
| Sharpe, gross, best-net half-life | 0.88 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.07 |
| best-net half-life | 10 | 10 |
| style R² | 0.67 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.94 | **0.52** | 0.01 | 0.73 | 0.76 |
| unsmoothed (h0) | 0.94 | 0.52 | 0.01 | 0.73 | 0.76 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.39 | 0.37 | 0.03 | -0.11 | 0.07 | 0.25 | -0.24 | -0.70 | -0.04 | -0.29 | 0.14 | 0.27 | 0.16 | 0.19 | -0.01 | 0.67 | -1.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.56 | 0.94 | -4.91% | 7.62% | 60.4% |
| 2 | -0.45 | 0.93 | -1.47% | 4.24% | 33.6% |
| 5 | -0.08 | 0.93 | -0.26% | 3.03% | 24.0% |
| 10 | 0.10 | 0.88 | 0.32% | 2.28% | 18.1% |
| 20 | 0.04 | 0.62 | 0.15% | 1.68% | 13.4% |
| 40 | -0.09 | 0.33 | -0.32% | 1.26% | 10.0% |
| 60 | -0.16 | 0.20 | -0.59% | 1.09% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | -0.03 | -0.04 | -0.04 | -0.04 | -0.07 | -0.08 | -0.03 | -0.02 | 0.03 | 0.07 | 0.06 | 0.04 | -0.01 | -0.04 | -0.02 | 0.03 | -0.08 | -0.14 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 1.72 | -3.56 | 1.72 | -3.56 | 2.06 | 0.75 |
| 2013 | 0.45 | 2.00 | -4.33 | 2.00 | -4.33 | 0.69 | -0.88 |
| 2014 | 0.30 | 0.61 | -3.42 | 0.61 | -3.42 | 0.01 | -1.01 |
| 2015 | 0.49 | 1.32 | -2.53 | 1.32 | -2.53 | -0.41 | -1.37 |
| 2016 | 0.01 | 0.55 | -3.12 | 0.55 | -3.12 | 1.70 | 0.62 |
| 2017 | 0.42 | 0.69 | -4.64 | 0.69 | -4.64 | 0.97 | -0.44 |
| 2018 | 0.46 | 2.13 | -2.49 | 2.13 | -2.49 | 0.16 | -1.10 |
| 2019 | -0.20 | -0.55 | -4.62 | -0.55 | -4.62 | 1.49 | 0.33 |
| 2020 | 0.78 | 1.82 | 0.78 | 1.82 | 0.78 | 1.42 | 1.07 |
| 2021 | -0.13 | 0.48 | -1.66 | 0.48 | -1.66 | 1.29 | 0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.94

- Top 1% of name-days: 42% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 2.96% against 2.96%).
- Against the market: long side 1.47% a year (Sharpe 0.90), short side 1.49% (Sharpe 0.94; positive = its names lagged the market); long share 50%. Raw: long 9.35%, short -6.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 1.35% | 1.12 | 0.33 |
| mid | 33% | 0.98% | 0.75 | 0.34 |
| high | 21% | 0.62% | 0.51 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.029% | -1.0% | 1336 |
| AVAN@2008-04-07 | CLDX | -0.028% | -0.9% | 900 |
| KOP@2006-02-01 | KOP | 0.027% | 0.9% | 2501 |
| GCO@2004-01-02 | GCO | 0.025% | 0.8% | 2475 |
| GIII@2004-01-02 | GIII | 0.025% | 0.8% | 2454 |
| MBI@2004-01-02 | MBI | -0.024% | -0.8% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.024% | 0.8% | 2496 |
| HZNP@2011-07-28 | HZNP | 0.023% | 0.8% | 1945 |
| EBIX@2004-01-02 | EBIX | -0.023% | -0.8% | 2496 |
| AKCA@2017-07-14 | AKCA | 0.023% | 0.8% | 450 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00101 | 145.0% | 0.1459% | 0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00071 | 193.5% | 0.1379% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00105 | 119.6% | 0.1259% | 0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00042 | 295.4% | 0.1231% | 0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00123 | 99.8% | 0.1229% | 0.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00124 | 96.0% | -0.1186% | -0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00095 | 121.7% | 0.1154% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00088 | 130.4% | 0.1152% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00102 | 109.7% | 0.1124% | 0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00116 | 95.2% | -0.1101% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.16 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **46,888**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
