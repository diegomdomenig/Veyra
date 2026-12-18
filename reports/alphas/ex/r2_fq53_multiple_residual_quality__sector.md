# r2_fq53_multiple_residual_quality__sector

As the main score fitted separately within each 1-digit SIC sector (0-1, 2, 3, 4, 5, 7, 8-9), 2-digit dummies inside: the pricing of margins and growth may differ by sector.

Family FU-Q, catalogue idea FQ53; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.64 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.27 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 12% / -54% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.39 |
| IC t-stat (Newey-West, 10 lags) | -1.06 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0016 / -1.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.82 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / -0.10% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 71% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.30 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.29 | 0.30 |
| residual Sharpe after momentum and reversal | 0.64 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.26 |
| rank IC x 100 | -0.16 | -0.34 |
| IC t-stat | -1.06 | -1.79 |
| P&L t-stat, gross, unsmoothed | 0.82 | 0.89 |
| Sharpe, gross, best-net half-life | 0.29 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | 0.09 |
| best-net half-life | 0 | 0 |
| style R² | 0.68 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.29 | **0.64** | -0.41 | 0.06 | 0.45 |
| unsmoothed (h0) | 0.29 | 0.64 | -0.41 | 0.06 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.10 | -0.34 | -0.04 | 0.06 | -0.01 | -0.65 | -0.07 | -0.48 | -0.02 | 0.37 | 0.44 | 0.49 | 0.46 | -0.25 | 0.68 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.00 | 0.29 | 0.01% | 0.55% | 4.4% |
| 2 | -0.03 | 0.20 | -0.07% | 0.37% | 2.9% |
| 5 | -0.07 | 0.14 | -0.18% | 0.32% | 2.6% |
| 10 | -0.10 | 0.10 | -0.27% | 0.30% | 2.4% |
| 20 | -0.13 | 0.06 | -0.37% | 0.28% | 2.2% |
| 40 | -0.15 | 0.04 | -0.42% | 0.27% | 2.2% |
| 60 | -0.14 | 0.04 | -0.41% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.18 | -0.19 | -0.21 | -0.22 | -0.22 | -0.22 | -0.23 | -0.23 | -0.23 | -0.23 | -0.25 | -0.26 | -0.27 | -0.28 | -0.28 | -0.29 | -0.28 | -0.29 | -0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 0.88 | 0.43 | 0.88 | 0.43 | 0.88 | 0.43 |
| 2013 | 0.41 | 0.45 | -0.02 | 0.45 | -0.02 | 0.45 | -0.02 |
| 2014 | 0.50 | 1.63 | 1.23 | 1.63 | 1.23 | 1.63 | 1.23 |
| 2015 | -0.63 | -0.48 | -0.79 | -0.48 | -0.79 | -0.48 | -0.79 |
| 2016 | 0.73 | 2.42 | 2.07 | 2.42 | 2.07 | 2.42 | 2.07 |
| 2017 | -0.24 | -0.51 | -0.88 | -0.51 | -0.88 | -0.51 | -0.88 |
| 2018 | -0.58 | -0.92 | -1.23 | -0.92 | -1.23 | -0.92 | -1.23 |
| 2019 | -0.71 | -0.08 | -0.33 | -0.08 | -0.33 | -0.08 | -0.33 |
| 2020 | -1.29 | -1.00 | -1.21 | -1.00 | -1.21 | -1.00 | -1.21 |
| 2021 | 0.18 | 1.64 | 1.43 | 1.64 | 1.43 | 1.64 | 1.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.29

- Top 1% of name-days: 41% of the gross P&L (12% of the absolute contributions); top 10 names: -54%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.75% against 0.81%).
- Against the market: long side 0.91% a year (Sharpe 0.67), short side -0.10% (Sharpe -0.05; positive = its names lagged the market); long share 113%. Raw: long 8.79%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 0.61% | 0.62 | 0.32 |
| mid | -4% | -0.03% | -0.02 | 0.34 |
| high | 29% | 0.23% | 0.17 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.080% | -9.9% | 565 |
| TWP@2004-01-02 | TREX | -0.060% | -7.5% | 2471 |
| TSLA@2010-06-29 | TSLA | -0.058% | -7.2% | 2478 |
| MPWR@2004-11-19 | MPWR | -0.056% | -6.9% | 2468 |
| Z@2011-07-20 | Z | 0.048% | 6.0% | 2391 |
| RUN@2015-08-05 | RUN | -0.047% | -5.9% | 1300 |
| DXCM@2005-04-14 | DXCM | -0.047% | -5.9% | 2479 |
| RGEN@2004-01-02 | RGEN | -0.046% | -5.7% | 1911 |
| ACAD@2004-05-27 | ACAD | -0.045% | -5.6% | 2244 |
| ENPH@2012-03-30 | ENPH | -0.044% | -5.5% | 989 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00188 | 168.1% | -0.3155% | -3.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00167 | 151.2% | -0.2519% | -3.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00134 | 170.8% | 0.2286% | 2.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00096 | 230.9% | 0.2228% | 2.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00153 | 114.4% | -0.1747% | -2.2% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00162 | 101.1% | -0.1635% | -2.0% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00211 | 76.3% | -0.1611% | -2.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00140 | 112.2% | -0.1565% | -1.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00120 | 130.4% | 0.1563% | 1.9% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00174 | 89.7% | -0.1557% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | -0.26 | -0.30 |

## Trials

Trials in this window, every evaluation counted: **68,007**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
