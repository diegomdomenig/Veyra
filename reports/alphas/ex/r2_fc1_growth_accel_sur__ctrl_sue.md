# r2_fc1_growth_accel_sur__ctrl_sue

Control: revenue SUE (seasonal surprise, the level of the change rather than its acceleration), held 60 sessions from the release.

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.63 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -88% / 11% / 8% |
| rank IC (1 session ahead), mean | 0.0093 |
| IC information ratio, annualised | 2.06 |
| IC t-stat (Newey-West, 10 lags) | 6.20 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0093 / 6.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.73 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 0.92% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.56% / -0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.37 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.55 | 0.37 |
| residual Sharpe after momentum and reversal | 0.34 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.43 |
| rank IC x 100 | 0.93 | 0.97 |
| IC t-stat | 6.20 | 5.69 |
| P&L t-stat, gross, unsmoothed | 1.73 | 1.19 |
| Sharpe, gross, best-net half-life | 0.51 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.19 |
| best-net half-life | 10 | 20 |
| style R² | 0.76 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.55 | **0.34** | 0.50 | 0.04 | 0.61 |
| unsmoothed (h0) | 0.55 | 0.34 | 0.50 | 0.04 | 0.61 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.15 | 0.22 | 0.03 | -0.03 | 0.09 | 0.69 | -0.09 | 0.50 | 0.09 | -0.44 | -0.42 | -0.29 | -0.32 | 0.57 | 0.76 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 0.55 | 0.45% | 0.91% | 7.2% |
| 2 | 0.24 | 0.51 | 0.70% | 0.56% | 4.5% |
| 5 | 0.28 | 0.51 | 0.83% | 0.43% | 3.4% |
| 10 | 0.31 | 0.51 | 0.92% | 0.33% | 2.7% |
| 20 | 0.31 | 0.50 | 0.92% | 0.30% | 2.4% |
| 40 | 0.28 | 0.46 | 0.82% | 0.29% | 2.3% |
| 60 | 0.26 | 0.44 | 0.77% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.93 | 0.94 | 0.94 | 0.95 | 0.94 | 0.95 | 0.94 | 0.92 | 0.90 | 0.88 | 0.90 | 0.90 | 0.89 | 0.87 | 0.87 | 0.86 | 0.87 | 0.87 | 0.88 | 0.85 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.50 | 0.47 | -0.20 | 0.47 | -0.20 | 0.40 | 0.07 |
| 2013 | 0.35 | -0.53 | -1.36 | -0.53 | -1.36 | -0.24 | -0.64 |
| 2014 | 0.79 | 1.27 | 0.46 | 1.27 | 0.46 | 1.63 | 1.24 |
| 2015 | 1.47 | 1.59 | 1.16 | 1.59 | 1.16 | 1.69 | 1.47 |
| 2016 | -0.24 | -1.59 | -1.99 | -1.59 | -1.99 | -1.81 | -2.01 |
| 2017 | 1.79 | 2.65 | 2.10 | 2.65 | 2.10 | 2.70 | 2.45 |
| 2018 | 1.49 | 2.09 | 1.52 | 2.09 | 1.52 | 1.63 | 1.36 |
| 2019 | 0.78 | -0.13 | -0.59 | -0.13 | -0.59 | -0.15 | -0.38 |
| 2020 | 1.17 | 0.51 | 0.29 | 0.51 | 0.29 | 0.50 | 0.38 |
| 2021 | 1.21 | 0.61 | 0.26 | 0.61 | 0.26 | 0.37 | 0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.55

- Top 1% of name-days: -88% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.80% against 1.60%).
- Against the market: long side 1.59% a year (Sharpe 0.89), short side 0.01% (Sharpe 0.01; positive = its names lagged the market); long share 99%. Raw: long 9.46%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.36% | 0.36 | 0.30 |
| mid | 67% | 1.07% | 0.83 | 0.34 |
| high | 11% | 0.18% | 0.13 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.123% | -7.7% | 1858 |
| SGMS@2004-01-02 | SGMS | -0.048% | -3.0% | 2247 |
| W@2014-10-02 | W | 0.045% | 2.8% | 1413 |
| NFLX@2004-01-02 | NFLX | 0.042% | 2.6% | 2371 |
| GPAC@2015-10-29 | PRPL | 0.037% | 2.3% | 413 |
| ABMD@2004-01-02 | ABMD | 0.037% | 2.3% | 2252 |
| MPWR@2004-11-19 | MPWR | 0.036% | 2.2% | 2214 |
| EXAS@2004-01-02 | EXAS | 0.036% | 2.2% | 1767 |
| FTNT@2009-11-18 | FTNT | 0.036% | 2.2% | 2244 |
| PANW@2012-07-20 | PANW | 0.033% | 2.1% | 1921 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00244 | 134.8% | -0.3297% | -2.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00315 | 103.9% | -0.3275% | -2.0% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00325 | 67.9% | -0.2208% | -1.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00232 | 92.7% | -0.2147% | -1.3% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00353 | -60.0% | 0.2115% | 1.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00194 | 98.0% | 0.1897% | 1.2% |  |
| 2021-02-04 | GME@2004-01-02 | GME | -0.00397 | -42.1% | 0.1672% | 1.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00229 | 68.6% | -0.1571% | -1.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00086 | 168.1% | -0.1447% | -0.9% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00170 | 83.0% | -0.1413% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.89 | 0.98 | 0.91 |

## Trials

Trials in this window, every evaluation counted: **11,174**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
