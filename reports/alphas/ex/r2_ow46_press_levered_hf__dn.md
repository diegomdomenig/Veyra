# r2_ow46_press_levered_hf__dn

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; only sessions after a falling market (w-session EW return).

Family OW, catalogue idea OW46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.98 / 0.98 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.90 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 16% / -13% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.98 |
| IC t-stat (Newey-West, 10 lags) | 1.81 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 1.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.34 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.64 |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -1.37 |
| annual return, net of 5 bps | -0.67% |
| daily turnover | 7.7% |
| cost-model cost a year | 3.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / -0.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 37% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.61 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.82 | 0.61 |
| residual Sharpe after momentum and reversal | 0.98 | 0.95 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.68 |
| rank IC x 100 | 0.21 | 0.38 |
| IC t-stat | 1.81 | 2.48 |
| P&L t-stat, gross, unsmoothed | 2.34 | 1.87 |
| Sharpe, gross, best-net half-life | 0.26 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.29 |
| best-net half-life | 10 | 5 |
| style R² | 0.05 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.82 | **0.98** | -0.01 | -0.06 | 0.03 |
| unsmoothed (h0) | 0.82 | 0.98 | -0.01 | -0.06 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.13 | -0.02 | 0.05 | -0.04 | -0.02 | 0.09 | 0.12 | -0.03 | 0.10 | -0.02 | -0.07 | -0.06 | -0.08 | 0.01 | 0.05 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.64 | 0.82 | -2.39% | 3.47% | 27.5% |
| 2 | -0.61 | 0.55 | -1.07% | 1.88% | 14.9% |
| 5 | -0.50 | 0.35 | -0.96% | 1.43% | 11.4% |
| 10 | -0.33 | 0.26 | -0.67% | 0.97% | 7.7% |
| 20 | -0.40 | -0.00 | -0.84% | 0.59% | 4.7% |
| 40 | -0.42 | -0.06 | -0.87% | 0.48% | 3.8% |
| 60 | -0.41 | -0.07 | -0.84% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.13 | 0.07 | 0.14 | 0.11 | 0.06 | -0.01 | -0.03 | -0.10 | 0.13 | 0.24 | 0.05 | 0.10 | 0.01 | -0.08 | 0.08 | 0.04 | 0.10 | 0.07 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.34 | 0.26 | -3.62 | 0.26 | -3.62 | 0.35 | -0.57 |
| 2013 | -0.37 | -1.35 | -5.14 | -1.35 | -5.14 | -1.80 | -2.74 |
| 2014 | 0.60 | 1.54 | -1.35 | 1.54 | -1.35 | 0.24 | -0.47 |
| 2015 | 0.70 | 1.69 | -0.93 | 1.69 | -0.93 | 0.57 | -0.05 |
| 2016 | 0.01 | 0.61 | -1.26 | 0.61 | -1.26 | 0.39 | -0.16 |
| 2017 | 0.38 | 1.95 | -1.77 | 1.95 | -1.77 | 1.27 | 0.47 |
| 2018 | 0.34 | 0.39 | -2.18 | 0.39 | -2.18 | -0.09 | -0.81 |
| 2019 | 0.47 | 1.34 | -1.20 | 1.34 | -1.20 | -0.56 | -1.26 |
| 2020 | 0.33 | 0.60 | -0.79 | 0.60 | -0.79 | -0.05 | -0.42 |
| 2021 | -0.22 | 0.62 | -1.78 | 0.62 | -1.78 | 1.38 | 0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.82

- Top 1% of name-days: 65% of the gross P&L (16% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 1.23% against 1.18%).
- Against the market: long side 0.73% a year (Sharpe 0.75), short side 0.45% (Sharpe 0.34; positive = its names lagged the market); long share 62%. Raw: long 4.29%, short -3.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.42% | 0.49 | 0.15 |
| mid | 45% | 0.54% | 0.62 | 0.13 |
| high | 19% | 0.22% | 0.36 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.053% | -4.5% | 789 |
| GEVA@2011-11-04 | GEVA | -0.035% | -3.0% | 246 |
| INSM@2004-01-02 | INSM | -0.033% | -2.8% | 826 |
| ALLK@2018-07-19 | ALLK | -0.031% | -2.7% | 223 |
| TSRO@2012-06-28 | TSRO | -0.030% | -2.5% | 576 |
| PCR@2004-01-02 | TPC | 0.028% | 2.4% | 999 |
| KMRT@2004-01-02 | SHLD | -0.028% | -2.4% | 611 |
| FLXN@2014-02-12 |  | 0.027% | 2.3% | 454 |
| MBI@2004-01-02 | MBI | -0.027% | -2.3% | 999 |
| OPK@2007-06-13 | OPK | 0.026% | 2.2% | 520 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00182 | 295.4% | -0.5368% | -4.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00207 | 112.2% | -0.2326% | -2.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00182 | 121.7% | -0.2214% | -1.9% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00247 | 85.3% | -0.2106% | -1.8% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00206 | 101.1% | -0.2085% | -1.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00189 | 108.0% | -0.2046% | -1.7% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00252 | 71.9% | 0.1812% | 1.5% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00194 | 92.8% | -0.1795% | -1.5% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00203 | 87.3% | -0.1772% | -1.5% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00188 | -89.9% | -0.1691% | -1.4% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.39 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **42,058**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
