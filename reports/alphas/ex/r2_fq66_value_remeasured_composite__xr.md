# r2_fq66_value_remeasured_composite__xr

As the main score with each component ranked across the universe (xrank) instead of within industry (variant c).

Family FU-Q, catalogue idea FQ66; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.06** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.37 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.09 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -40% / 12% / -143% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.04 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.17 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.51% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / -0.32% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | 0.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.06 | 0.10 |
| residual Sharpe after momentum and reversal | 0.37 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | 0.15 |
| rank IC x 100 | -0.01 | 0.21 |
| IC t-stat | -0.04 | 0.85 |
| P&L t-stat, gross, unsmoothed | 0.17 | 0.30 |
| Sharpe, gross, best-net half-life | 0.06 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.03 |
| best-net half-life | 0 | 0 |
| style R² | 0.81 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.06 | **0.37** | -0.65 | 0.06 | 0.45 |
| unsmoothed (h0) | 0.06 | 0.37 | -0.65 | 0.06 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.11 | -0.43 | -0.03 | 0.08 | -0.15 | -0.63 | -0.03 | -0.51 | 0.04 | 0.47 | 0.48 | 0.60 | 0.42 | -0.42 | 0.81 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.12 | 0.06 | -0.51% | 0.52% | 4.1% |
| 2 | -0.15 | -0.01 | -0.64% | 0.35% | 2.8% |
| 5 | -0.19 | -0.06 | -0.81% | 0.31% | 2.5% |
| 10 | -0.21 | -0.09 | -0.93% | 0.30% | 2.3% |
| 20 | -0.24 | -0.12 | -1.03% | 0.29% | 2.3% |
| 40 | -0.27 | -0.14 | -1.13% | 0.28% | 2.2% |
| 60 | -0.27 | -0.14 | -1.14% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.04 | -0.05 | -0.07 | -0.08 | -0.09 | -0.09 | -0.10 | -0.11 | -0.11 | -0.10 | -0.11 | -0.12 | -0.13 | -0.13 | -0.14 | -0.15 | -0.15 | -0.16 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 0.74 | 0.36 | 0.74 | 0.36 | 0.74 | 0.36 |
| 2013 | 0.71 | 0.86 | 0.49 | 0.86 | 0.49 | 0.86 | 0.49 |
| 2014 | 0.62 | 0.18 | -0.12 | 0.18 | -0.12 | 0.18 | -0.12 |
| 2015 | -0.47 | -0.37 | -0.56 | -0.37 | -0.56 | -0.37 | -0.56 |
| 2016 | 1.35 | 2.33 | 2.13 | 2.33 | 2.13 | 2.33 | 2.13 |
| 2017 | -0.44 | -1.25 | -1.48 | -1.25 | -1.48 | -1.25 | -1.48 |
| 2018 | -0.63 | -0.64 | -0.86 | -0.64 | -0.86 | -0.64 | -0.86 |
| 2019 | -0.88 | -0.40 | -0.57 | -0.40 | -0.57 | -0.40 | -0.57 |
| 2020 | -1.85 | -1.23 | -1.34 | -1.23 | -1.34 | -1.23 | -1.34 |
| 2021 | 1.12 | 1.64 | 1.51 | 1.64 | 1.51 | 1.64 | 1.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.06

- Top 1% of name-days: -40% of the gross P&L (12% of the absolute contributions); top 10 names: -143%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.39% against 0.25%).
- Against the market: long side 0.58% a year (Sharpe 0.28), short side -0.32% (Sharpe -0.12; positive = its names lagged the market); long share 224%. Raw: long 8.46%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 451% | 1.15% | 0.76 | 0.32 |
| mid | -246% | -0.63% | -0.33 | 0.33 |
| high | -105% | -0.27% | -0.15 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.090% | -35.4% | 2478 |
| CVNA@2017-04-28 | CVNA | -0.062% | -24.3% | 903 |
| W@2014-10-02 | W | -0.057% | -22.4% | 1574 |
| AMZN@2004-01-02 | AMZN | -0.056% | -21.9% | 2517 |
| HEES@2006-01-31 | HEES | 0.052% | 20.6% | 2412 |
| MPWR@2004-11-19 | MPWR | -0.050% | -19.8% | 2468 |
| DPZ@2004-07-13 | DPZ | -0.049% | -19.3% | 2477 |
| STRP@2013-08-01 |  | -0.049% | -19.2% | 565 |
| DXCM@2005-04-14 | DXCM | -0.048% | -18.9% | 2479 |
| USNA@2004-01-02 | USNA | 0.045% | 17.7% | 2466 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00092 | 281.1% | -0.2577% | -10.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00254 | 87.7% | 0.2228% | 8.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00132 | 168.1% | -0.2211% | -8.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00093 | 230.9% | -0.2139% | -8.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00126 | 151.2% | -0.1911% | -7.5% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00192 | 83.0% | 0.1593% | 6.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00117 | 114.4% | -0.1333% | -5.3% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | 0.00222 | 59.3% | 0.1315% | 5.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00131 | 98.0% | -0.1282% | -5.1% |  |
| 2018-08-20 | LCI@2004-01-02 | LCI | 0.00196 | -60.4% | -0.1184% | -4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | -0.15 | -0.31 |

## Trials

Trials in this window, every evaluation counted: **75,476**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
