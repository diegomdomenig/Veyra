# r2_fc1_growth_accel_sur__acc2_cfo

Two-quarter cash-flow acceleration: g - g[2], g = SD4(CFO) / assets[4]; held 60 sessions from the 10-Q.

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.52 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.72 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -103% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 2.12 |
| IC t-stat (Newey-West, 10 lags) | 6.11 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 6.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.80 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / -0.00% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.49 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.60 | 0.49 |
| residual Sharpe after momentum and reversal | 0.52 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.60 |
| rank IC x 100 | 0.39 | 0.38 |
| IC t-stat | 6.11 | 5.92 |
| P&L t-stat, gross, unsmoothed | 1.80 | 1.48 |
| Sharpe, gross, best-net half-life | 0.47 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.60 | **0.52** | 0.08 | -0.00 | 0.07 |
| unsmoothed (h0) | 0.60 | 0.52 | 0.08 | -0.00 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.12 | 0.00 | -0.00 | -0.02 | -0.11 | 0.28 | 0.01 | 0.04 | 0.12 | -0.12 | -0.10 | -0.09 | -0.00 | 0.16 | 0.13 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | 0.60 | -0.47% | 1.01% | 8.0% |
| 2 | -0.50 | 0.26 | -0.66% | 0.76% | 6.0% |
| 5 | -0.38 | 0.30 | -0.50% | 0.64% | 5.1% |
| 10 | -0.29 | 0.27 | -0.39% | 0.50% | 4.0% |
| 20 | -0.10 | 0.42 | -0.14% | 0.46% | 3.6% |
| 40 | 0.02 | 0.48 | 0.03% | 0.42% | 3.3% |
| 60 | 0.04 | 0.47 | 0.06% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.31 | 0.25 | 0.24 | 0.24 | 0.23 | 0.22 | 0.21 | 0.21 | 0.21 | 0.22 | 0.20 | 0.21 | 0.22 | 0.22 | 0.24 | 0.24 | 0.20 | 0.20 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 0.49 | -0.58 | 0.49 | -0.58 | 0.38 | -0.19 |
| 2013 | 0.23 | -0.12 | -1.40 | -0.12 | -1.40 | -0.51 | -1.02 |
| 2014 | 0.23 | 0.69 | -0.40 | 0.69 | -0.40 | 1.16 | 0.68 |
| 2015 | 0.60 | 1.32 | 0.26 | 1.32 | 0.26 | -0.42 | -0.89 |
| 2016 | 0.57 | 1.42 | 0.27 | 1.42 | 0.27 | 1.90 | 1.36 |
| 2017 | 0.74 | 3.27 | 2.13 | 3.27 | 2.13 | 1.75 | 1.33 |
| 2018 | 0.44 | 1.29 | 0.14 | 1.29 | 0.14 | 1.69 | 1.20 |
| 2019 | 0.11 | -0.19 | -1.29 | -0.19 | -1.29 | 0.29 | -0.14 |
| 2020 | 0.05 | -1.74 | -2.33 | -1.74 | -2.33 | -1.63 | -1.95 |
| 2021 | 0.60 | 1.79 | 0.94 | 1.79 | 0.94 | 1.45 | 1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.60

- Top 1% of name-days: -103% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 0.89% against 0.79%).
- Against the market: long side 0.77% a year (Sharpe 0.62), short side 0.02% (Sharpe 0.01; positive = its names lagged the market); long share 98%. Raw: long 8.63%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.39% | 0.50 | 0.33 |
| mid | 29% | 0.23% | 0.29 | 0.34 |
| high | 22% | 0.17% | 0.24 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.082% | -10.5% | 2087 |
| NVAX@2004-01-02 | NVAX | 0.056% | 7.2% | 878 |
| ICPT@2012-10-11 | ICPT | -0.052% | -6.5% | 1763 |
| LCI@2004-01-02 | LCI | 0.046% | 5.9% | 1486 |
| X@2004-01-02 | X | 0.039% | 4.9% | 2263 |
| AIMT@2015-08-06 |  | -0.037% | -4.7% | 846 |
| PBYI@2012-10-19 | PBYI | 0.035% | 4.5% | 1770 |
| HTI@2004-11-01 | HALO | 0.034% | 4.3% | 2118 |
| KMRT@2004-01-02 | SHLD | 0.033% | 4.2% | 1334 |
| GDP@2004-01-02 | GDP | -0.033% | -4.2% | 670 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00139 | 295.4% | 0.4106% | 5.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00334 | 103.9% | -0.3468% | -4.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00119 | 230.9% | -0.2757% | -3.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00137 | 171.6% | -0.2347% | -3.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00170 | 130.4% | -0.2217% | -2.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00157 | 134.8% | -0.2121% | -2.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00111 | 168.1% | 0.1863% | 2.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00120 | 145.0% | 0.1747% | 2.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00127 | 130.0% | -0.1653% | -2.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00083 | 172.2% | 0.1424% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.34 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **55,890**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
