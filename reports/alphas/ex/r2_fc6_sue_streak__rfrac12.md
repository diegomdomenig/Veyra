# r2_fc6_sue_streak__rfrac12

Revenue track record over 12 quarters: share with revenue above the same quarter a year earlier (public by the release, at least 9), minus 0.5; state.

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.32 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.62 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -79% / 12% / -2% |
| rank IC (1 session ahead), mean | 0.0075 |
| IC information ratio, annualised | 1.89 |
| IC t-stat (Newey-West, 10 lags) | 5.64 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 7% |
| event IC (scored names only), mean / t-stat | 0.0073 / 5.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.67 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 0.69% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.04% / 0.18% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.44 |
| best-gross half-life | 0 | 20 |
| Sharpe, gross, unsmoothed | 0.54 | 0.42 |
| residual Sharpe after momentum and reversal | 0.32 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.51 |
| rank IC x 100 | 0.75 | 0.85 |
| IC t-stat | 5.64 | 5.71 |
| P&L t-stat, gross, unsmoothed | 1.67 | 1.33 |
| Sharpe, gross, best-net half-life | 0.54 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.26 |
| best-net half-life | 20 | 20 |
| style R² | 0.62 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.54 | **0.32** | 0.27 | 0.06 | 0.29 |
| unsmoothed (h0) | 0.54 | 0.32 | 0.27 | 0.06 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.12 | 0.18 | 0.07 | -0.03 | 0.08 | 0.45 | -0.07 | 0.57 | 0.00 | -0.45 | -0.42 | -0.26 | -0.34 | 0.52 | 0.62 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.30 | 0.54 | 0.71% | 0.31% | 2.4% |
| 2 | 0.31 | 0.54 | 0.72% | 0.28% | 2.2% |
| 5 | 0.31 | 0.54 | 0.71% | 0.27% | 2.1% |
| 10 | 0.31 | 0.54 | 0.71% | 0.26% | 2.1% |
| 20 | 0.31 | 0.54 | 0.69% | 0.26% | 2.0% |
| 40 | 0.30 | 0.54 | 0.66% | 0.26% | 2.0% |
| 60 | 0.29 | 0.53 | 0.63% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.75 | 0.75 | 0.74 | 0.73 | 0.73 | 0.73 | 0.74 | 0.73 | 0.74 | 0.73 | 0.73 | 0.72 | 0.72 | 0.71 | 0.70 | 0.71 | 0.71 | 0.71 | 0.71 | 0.71 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.75 | 1.13 | 0.72 | 1.13 | 0.72 | 1.14 | 0.77 |
| 2013 | -0.06 | -1.20 | -1.64 | -1.20 | -1.64 | -1.10 | -1.51 |
| 2014 | 0.32 | 0.86 | 0.44 | 0.86 | 0.44 | 0.76 | 0.36 |
| 2015 | 1.39 | 2.40 | 2.11 | 2.40 | 2.11 | 2.42 | 2.14 |
| 2016 | -0.18 | -1.34 | -1.58 | -1.34 | -1.58 | -1.28 | -1.51 |
| 2017 | 1.23 | 1.40 | 1.14 | 1.40 | 1.14 | 1.36 | 1.12 |
| 2018 | 1.45 | 2.50 | 2.25 | 2.50 | 2.25 | 2.53 | 2.30 |
| 2019 | 0.81 | -0.16 | -0.43 | -0.16 | -0.43 | -0.15 | -0.41 |
| 2020 | 1.22 | 1.39 | 1.22 | 1.39 | 1.22 | 1.41 | 1.23 |
| 2021 | 0.53 | -0.85 | -1.01 | -0.85 | -1.01 | -0.96 | -1.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.54

- Top 1% of name-days: -79% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.42% against 1.26%).
- Against the market: long side 1.06% a year (Sharpe 0.68), short side 0.22% (Sharpe 0.17; positive = its names lagged the market); long share 83%. Raw: long 8.91%, short -7.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.50% | 0.55 | 0.29 |
| mid | 57% | 0.72% | 0.70 | 0.32 |
| high | 3% | 0.04% | 0.04 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.088% | -7.0% | 2285 |
| NFLX@2004-01-02 | NFLX | 0.075% | 6.0% | 2517 |
| CSC@2004-01-02 |  | -0.049% | -3.8% | 1340 |
| APOL@2004-01-02 |  | 0.048% | 3.8% | 1294 |
| ANR@2005-02-15 | ANR | -0.048% | -3.8% | 564 |
| IMMU@2004-01-02 |  | -0.047% | -3.7% | 926 |
| SYNA@2004-01-02 | SYNA | -0.045% | -3.6% | 2248 |
| FTNT@2009-11-18 | FTNT | 0.044% | 3.5% | 2121 |
| JCP@2004-01-02 | JCP | 0.043% | 3.4% | 1385 |
| TASR@2004-01-02 | AXON | 0.041% | 3.3% | 2121 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00155 | 134.8% | -0.2094% | -1.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00187 | 103.9% | -0.1943% | -1.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00255 | 68.6% | -0.1747% | -1.4% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.00808 | 18.8% | -0.1517% | -1.2% |  |
| 2012-05-16 | JCP@2004-01-02 | JCP | -0.00754 | -19.7% | 0.1488% | 1.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00097 | 151.2% | -0.1467% | -1.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00166 | 87.7% | -0.1457% | -1.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00151 | 95.2% | -0.1440% | -1.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00153 | 92.7% | -0.1421% | -1.1% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00218 | 61.9% | -0.1351% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.86 | 0.68 | 0.69 |

## Trials

Trials in this window, every evaluation counted: **48,092**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
