# r2_fq2_cbop_true__blend

Mean of the cross-sectional ranks of the main score and (CFO + R&D) / assets a year earlier (either alone where the other is missing).

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.21** |
| Sharpe, gross, unsmoothed | 1.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.20 / 1.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.42 / 1.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -36% / 13% / 8% |
| rank IC (1 session ahead), mean | 0.0088 |
| IC information ratio, annualised | 2.84 |
| IC t-stat (Newey-West, 10 lags) | 8.46 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0088 / 8.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.41 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.92 |
| Sharpe, net, traded one session later | 0.84 |
| Sharpe, net of the cost model ($100M) | 0.57 |
| annual return, net of 5 bps | 1.89% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.37% / 1.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.21 | 0.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.21 | 0.44 |
| residual Sharpe after momentum and reversal | 1.20 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 1.42 | 0.59 |
| rank IC x 100 | 0.88 | 1.06 |
| IC t-stat | 8.46 | 6.60 |
| P&L t-stat, gross, unsmoothed | 3.41 | 1.27 |
| Sharpe, gross, best-net half-life | 1.21 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.92 | 0.28 |
| best-net half-life | 0 | 0 |
| style R² | 0.36 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.21 | **1.20** | 0.16 | -0.03 | 0.12 |
| unsmoothed (h0) | 1.21 | 1.20 | 0.16 | -0.03 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.18 | -0.19 | 0.10 | 0.02 | -0.13 | 0.28 | 0.06 | 0.19 | 0.16 | -0.16 | -0.26 | 0.25 | -0.21 | 0.16 | 0.36 | 0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.92 | 1.21 | 1.89% | 0.35% | 2.8% |
| 2 | 0.84 | 1.11 | 1.73% | 0.31% | 2.4% |
| 5 | 0.79 | 1.05 | 1.61% | 0.29% | 2.3% |
| 10 | 0.75 | 1.01 | 1.53% | 0.28% | 2.2% |
| 20 | 0.74 | 1.00 | 1.49% | 0.28% | 2.2% |
| 40 | 0.76 | 1.02 | 1.52% | 0.27% | 2.1% |
| 60 | 0.78 | 1.04 | 1.55% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.88 | 0.86 | 0.84 | 0.82 | 0.81 | 0.81 | 0.80 | 0.80 | 0.79 | 0.78 | 0.78 | 0.77 | 0.76 | 0.76 | 0.76 | 0.76 | 0.76 | 0.75 | 0.75 | 0.75 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | -0.50 | -0.85 | -0.50 | -0.85 | -0.50 | -0.85 |
| 2013 | 0.13 | -0.28 | -0.68 | -0.28 | -0.68 | -0.28 | -0.68 |
| 2014 | 1.00 | 0.24 | -0.08 | 0.24 | -0.08 | 0.24 | -0.08 |
| 2015 | 1.05 | 2.80 | 2.45 | 2.80 | 2.45 | 2.80 | 2.45 |
| 2016 | 0.51 | 0.89 | 0.55 | 0.89 | 0.55 | 0.89 | 0.55 |
| 2017 | 1.20 | 0.96 | 0.64 | 0.96 | 0.64 | 0.96 | 0.64 |
| 2018 | 1.69 | 3.41 | 3.11 | 3.41 | 3.11 | 3.41 | 3.11 |
| 2019 | 0.18 | -1.20 | -1.54 | -1.20 | -1.54 | -1.20 | -1.54 |
| 2020 | 0.67 | 1.04 | 0.79 | 1.04 | 0.79 | 1.04 | 0.79 |
| 2021 | 2.11 | 3.18 | 2.97 | 3.18 | 2.97 | 3.18 | 2.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.21

- Top 1% of name-days: -36% of the gross P&L (13% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.42 (return a year 2.83% against 2.49%).
- Against the market: long side 1.37% a year (Sharpe 0.73), short side 1.10% (Sharpe 0.59; positive = its names lagged the market); long share 55%. Raw: long 9.24%, short -6.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.98% | 0.97 | 0.32 |
| mid | 29% | 0.72% | 0.70 | 0.35 |
| high | 32% | 0.79% | 0.73 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | 0.074% | 3.0% | 2424 |
| GME@2004-01-02 | GME | -0.067% | -2.7% | 2285 |
| MED@2004-01-02 | MED | 0.064% | 2.6% | 2465 |
| ALNY@2004-05-28 | ALNY | -0.061% | -2.4% | 2517 |
| TASR@2004-01-02 | AXON | 0.054% | 2.2% | 2266 |
| NTLA@2016-05-06 | NTLA | 0.051% | 2.1% | 1048 |
| DPZ@2004-07-13 | DPZ | 0.048% | 1.9% | 2477 |
| EDMC@2009-10-02 | EDMC | 0.047% | 1.9% | 147 |
| EXAS@2004-01-02 | EXAS | -0.047% | -1.9% | 2469 |
| TWP@2004-01-02 | TREX | 0.045% | 1.8% | 2471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00125 | 295.4% | -0.3696% | -1.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00118 | 281.1% | -0.3327% | -1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00177 | 168.1% | -0.2973% | -1.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00191 | 146.0% | 0.2786% | 1.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00203 | 130.4% | 0.2644% | 1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00118 | 171.6% | -0.2032% | -0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00102 | 199.7% | 0.2028% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00119 | 170.8% | -0.2026% | -0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00093 | 193.5% | -0.1809% | -0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00075 | 230.9% | 0.1733% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.91 | 0.76 | 1.00 |

## Trials

Trials in this window, every evaluation counted: **53,328**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
