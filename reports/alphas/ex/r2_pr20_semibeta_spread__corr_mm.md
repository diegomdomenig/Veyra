# r2_pr20_semibeta_spread__corr_mm

Minus ρM⁻ ⟂ ρ on uncentred daily returns, rolling (no monthly formation).

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.62 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.33 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 149% / 12% / -8% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.75 |
| IC t-stat (Newey-West, 10 lags) | -2.41 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0021 / -2.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.02 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.18% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.25% / 0.29% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.33 | 0.13 |
| residual Sharpe after momentum and reversal | 0.62 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.09 |
| rank IC x 100 | -0.21 | -0.45 |
| IC t-stat | -2.41 | -3.45 |
| P&L t-stat, gross, unsmoothed | 1.02 | 0.41 |
| Sharpe, gross, best-net half-life | 0.28 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.17 |
| best-net half-life | 2 | 2 |
| style R² | 0.49 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.33 | **0.62** | -0.26 | 0.06 | 0.42 |
| unsmoothed (h0) | 0.33 | 0.62 | -0.26 | 0.06 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.02 | -0.16 | -0.01 | 0.03 | 0.11 | -0.64 | -0.01 | -0.09 | -0.07 | 0.19 | 0.15 | 0.20 | 0.11 | -0.13 | 0.49 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.33 | -0.35% | 0.70% | 5.6% |
| 2 | -0.10 | 0.28 | -0.18% | 0.45% | 3.5% |
| 5 | -0.12 | 0.21 | -0.23% | 0.37% | 3.0% |
| 10 | -0.15 | 0.16 | -0.28% | 0.34% | 2.7% |
| 20 | -0.20 | 0.11 | -0.36% | 0.31% | 2.4% |
| 40 | -0.27 | 0.02 | -0.50% | 0.29% | 2.3% |
| 60 | -0.34 | -0.05 | -0.63% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.21 | -0.20 | -0.21 | -0.22 | -0.23 | -0.23 | -0.22 | -0.22 | -0.23 | -0.22 | -0.21 | -0.21 | -0.21 | -0.20 | -0.21 | -0.20 | -0.20 | -0.20 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.57 | 0.00 | 0.57 | 0.00 | 0.44 | 0.02 |
| 2013 | -0.03 | -0.09 | -0.75 | -0.09 | -0.75 | -0.05 | -0.53 |
| 2014 | -0.13 | 0.35 | -0.24 | 0.35 | -0.24 | 0.35 | -0.07 |
| 2015 | -0.41 | 0.66 | 0.14 | 0.66 | 0.14 | 0.73 | 0.36 |
| 2016 | 0.02 | 1.35 | 0.78 | 1.35 | 0.78 | 1.29 | 0.87 |
| 2017 | -0.36 | -0.90 | -1.43 | -0.90 | -1.43 | -0.71 | -1.09 |
| 2018 | -0.25 | 0.44 | -0.14 | 0.44 | -0.14 | 0.39 | -0.03 |
| 2019 | -0.41 | -0.47 | -1.04 | -0.47 | -1.04 | -0.39 | -0.79 |
| 2020 | -0.06 | 1.39 | 1.06 | 1.39 | 1.06 | 1.03 | 0.75 |
| 2021 | -0.63 | -0.52 | -1.06 | -0.52 | -1.06 | -0.52 | -0.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.33

- Top 1% of name-days: 149% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.59% against 0.60%).
- Against the market: long side 0.28% a year (Sharpe 0.29), short side 0.35% (Sharpe 0.27; positive = its names lagged the market); long share 44%. Raw: long 8.12%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 0.38% | 0.42 | 0.34 |
| mid | -8% | -0.05% | -0.05 | 0.34 |
| high | 45% | 0.27% | 0.31 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | 0.046% | 7.6% | 2475 |
| NVAX@2004-01-02 | NVAX | -0.042% | -6.9% | 985 |
| SPWRA@2008-09-30 | SPWR | 0.039% | 6.5% | 2331 |
| NFLX@2004-01-02 | NFLX | 0.038% | 6.4% | 2517 |
| TDOC@2015-07-01 | TDOC | -0.037% | -6.2% | 1342 |
| AKN@2004-11-24 | AKRX | -0.036% | -5.9% | 1761 |
| DVAX@2004-02-19 | DVAX | 0.034% | 5.6% | 1029 |
| W@2014-10-02 | W | -0.032% | -5.3% | 1574 |
| WATT@2014-03-28 | WATT | -0.031% | -5.1% | 669 |
| FIZ@2004-01-02 | FIZZ | -0.030% | -5.0% | 1471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00158 | 168.1% | -0.2663% | -4.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00131 | 199.7% | -0.2621% | -4.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00083 | 295.4% | 0.2464% | 4.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00085 | 281.1% | -0.2387% | -4.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00129 | 130.0% | -0.1683% | -2.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00155 | 103.9% | -0.1614% | -2.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00091 | 171.6% | -0.1562% | -2.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00127 | 121.7% | -0.1542% | -2.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00124 | 110.5% | -0.1365% | -2.3% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00131 | 87.3% | -0.1148% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.26 | -0.37 |

## Trials

Trials in this window, every evaluation counted: **11,874**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
