# r2_pa37_small_vs_large_twin__exj

PA37 [exJ]: NaN for 5 sessions after a JUMP day.

Family PX-A, catalogue idea PA37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.30 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.87 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 92% / 12% / 4% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.40 |
| IC t-stat (Newey-West, 10 lags) | -1.08 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0015 / -1.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.88 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.01 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -1.78 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 13.7% |
| cost-model cost a year | 6.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.11% / 0.50% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 48% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.85 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.83 | 0.85 |
| residual Sharpe after momentum and reversal | 0.30 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.88 |
| rank IC x 100 | -0.15 | -0.16 |
| IC t-stat | -1.08 | -1.07 |
| P&L t-stat, gross, unsmoothed | 1.88 | 1.93 |
| Sharpe, gross, best-net half-life | 0.54 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.08 |
| best-net half-life | 20 | 20 |
| style R² | 0.45 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.83 | **0.30** | -0.00 | 0.68 | 0.78 |
| unsmoothed (h0) | 0.83 | 0.30 | -0.00 | 0.68 | 0.78 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.30 | -0.01 | -0.09 | 0.07 | 0.19 | -0.42 | -0.40 | -0.12 | -0.32 | 0.19 | 0.25 | 0.15 | 0.19 | -0.07 | 0.45 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.01 | 0.83 | -5.71% | 7.83% | 62.2% |
| 2 | -0.88 | 0.72 | -2.52% | 4.32% | 34.3% |
| 5 | -0.44 | 0.71 | -1.24% | 2.99% | 23.7% |
| 10 | -0.17 | 0.71 | -0.49% | 2.26% | 17.9% |
| 20 | -0.12 | 0.54 | -0.35% | 1.72% | 13.7% |
| 40 | -0.17 | 0.32 | -0.55% | 1.33% | 10.5% |
| 60 | -0.23 | 0.19 | -0.76% | 1.15% | 9.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.13 | -0.18 | -0.29 | -0.28 | -0.22 | -0.17 | -0.04 | 0.04 | 0.16 | 0.20 | 0.14 | 0.05 | -0.06 | -0.04 | -0.02 | -0.15 | -0.16 | -0.10 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 3.09 | -1.69 | 3.09 | -1.69 | 1.95 | 1.06 |
| 2013 | -0.23 | 1.53 | -3.44 | 1.53 | -3.44 | -0.54 | -1.64 |
| 2014 | -0.38 | -0.13 | -3.80 | -0.13 | -3.80 | -0.45 | -1.18 |
| 2015 | -0.16 | 0.72 | -2.96 | 0.72 | -2.96 | -0.48 | -1.20 |
| 2016 | -0.90 | -1.94 | -6.03 | -1.94 | -6.03 | 1.19 | 0.37 |
| 2017 | 0.08 | -0.03 | -4.37 | -0.03 | -4.37 | 1.05 | 0.10 |
| 2018 | 0.00 | 1.12 | -2.93 | 1.12 | -2.93 | -0.01 | -0.87 |
| 2019 | -0.64 | -1.25 | -5.28 | -1.25 | -5.28 | 1.43 | 0.60 |
| 2020 | 0.34 | 2.37 | 1.06 | 2.37 | 1.06 | 0.32 | -0.02 |
| 2021 | -0.08 | 1.24 | -1.41 | 1.24 | -1.41 | 1.53 | 0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.83

- Top 1% of name-days: 92% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 2.41% against 2.37%).
- Against the market: long side 1.32% a year (Sharpe 0.64), short side 1.06% (Sharpe 0.45; positive = its names lagged the market); long share 55%. Raw: long 9.20%, short -6.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.99% | 0.48 | 0.67 |
| mid | 58% | 1.38% | 1.01 | 0.33 |
| high | 0% | 0.00% | 0.04 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 | CWEI | -0.093% | -3.9% | 1118 |
| HOLI@2008-08-01 | HOLI | 0.071% | 3.0% | 2329 |
| MGNX@2013-10-10 | MGNX | 0.065% | 2.7% | 1370 |
| CHRS@2014-11-06 | CHRS | 0.056% | 2.4% | 1410 |
| ICPT@2012-10-11 | ICPT | -0.056% | -2.3% | 291 |
| SSRI@2004-01-02 | SSRM | -0.054% | -2.3% | 2032 |
| HYH@2014-11-03 | AVNS | 0.051% | 2.1% | 1497 |
| BZH@2004-01-02 | BZH | 0.050% | 2.1% | 2066 |
| CENX@2004-01-02 | CENX | 0.048% | 2.0% | 1306 |
| MXWL@2004-01-02 | MXWL | -0.048% | -2.0% | 842 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00156 | 281.1% | -0.4374% | -1.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00295 | 109.7% | 0.3238% | 1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00144 | 193.5% | 0.2784% | 1.2% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | 0.00482 | 57.4% | 0.2771% | 1.2% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00281 | 95.1% | -0.2671% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00147 | 170.8% | 0.2517% | 1.1% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00262 | 95.9% | 0.2511% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00106 | 230.9% | 0.2454% | 1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00167 | 145.0% | 0.2415% | 1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00131 | 171.6% | 0.2252% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.08 | nan |

## Trials

Trials in this window, every evaluation counted: **80,404**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
