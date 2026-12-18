# r2_pm59_seasonality_resid

Mean residual (own beta, industry) return of the coming 21-session window in years 1-3 ago (at least 2), over sig_e sqrt(21) (catalogue main, capped).

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.25** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.13 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.31 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -205% / 13% / -15% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.33 |
| IC t-stat (Newey-West, 10 lags) | 3.94 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 3.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.03 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.16% / -0.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.01 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.25 | 0.01 |
| residual Sharpe after momentum and reversal | 0.13 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.06 |
| rank IC x 100 | 0.35 | 0.38 |
| IC t-stat | 3.94 | 3.44 |
| P&L t-stat, gross, unsmoothed | 0.78 | 0.04 |
| Sharpe, gross, best-net half-life | 0.03 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.66 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.25 | **0.13** | 0.14 | 0.00 | 0.11 |
| unsmoothed (h0) | 0.25 | 0.13 | 0.14 | 0.00 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | 0.15 | 0.06 | -0.03 | -0.01 | 0.49 | -0.05 | 0.71 | -0.02 | -0.38 | -0.42 | -0.28 | -0.36 | 0.33 | 0.66 | -0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.03 | 0.25 | -3.69% | 3.90% | 31.0% |
| 2 | -0.99 | 0.12 | -1.83% | 1.80% | 14.3% |
| 5 | -0.79 | 0.01 | -1.52% | 1.30% | 10.3% |
| 10 | -0.74 | -0.12 | -1.52% | 1.02% | 8.1% |
| 20 | -0.64 | -0.17 | -1.43% | 0.80% | 6.3% |
| 40 | -0.44 | -0.08 | -1.07% | 0.63% | 5.0% |
| 60 | -0.28 | 0.03 | -0.73% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.26 | 0.24 | 0.19 | 0.15 | 0.16 | 0.13 | 0.12 | 0.11 | 0.07 | 0.04 | 0.02 | 0.03 | -0.00 | -0.05 | -0.10 | -0.08 | -0.11 | -0.12 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.72 | 3.16 | -0.18 | 3.16 | -0.18 | 0.72 | 0.21 |
| 2013 | 0.31 | 0.66 | -2.74 | 0.66 | -2.74 | -0.90 | -1.45 |
| 2014 | 0.47 | 1.13 | -1.89 | 1.13 | -1.89 | 1.02 | 0.54 |
| 2015 | 1.24 | 3.82 | 1.29 | 3.82 | 1.29 | 2.20 | 1.90 |
| 2016 | 0.43 | -0.28 | -2.19 | -0.28 | -2.19 | -2.02 | -2.28 |
| 2017 | 1.19 | 2.45 | -0.26 | 2.45 | -0.26 | -1.03 | -1.47 |
| 2018 | 0.20 | 0.46 | -2.15 | 0.46 | -2.15 | -0.77 | -1.14 |
| 2019 | -0.68 | -2.86 | -5.49 | -2.86 | -5.49 | -0.61 | -0.94 |
| 2020 | -0.08 | -1.15 | -2.78 | -1.15 | -2.78 | 1.96 | 1.71 |
| 2021 | -0.30 | -1.55 | -3.24 | -1.55 | -3.24 | -0.67 | -0.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.25

- Top 1% of name-days: -205% of the gross P&L (13% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.55% against 0.46%).
- Against the market: long side 0.30% a year (Sharpe 0.28), short side 0.13% (Sharpe 0.13; positive = its names lagged the market); long share 69%. Raw: long 8.18%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.17% | 0.18 | 0.34 |
| mid | 36% | 0.16% | 0.17 | 0.33 |
| high | 28% | 0.13% | 0.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.049% | -10.7% | 2285 |
| DXCM@2005-04-14 | DXCM | 0.036% | 7.9% | 2517 |
| SHOP@2015-05-21 | SHOP | 0.033% | 7.2% | 1166 |
| WATT@2014-03-28 | WATT | -0.032% | -7.0% | 669 |
| TGTX@2013-05-30 | TGTX | -0.032% | -7.0% | 1501 |
| STRP@2013-08-01 |  | 0.031% | 6.9% | 565 |
| W@2014-10-02 | W | 0.031% | 6.8% | 1325 |
| ANAB@2017-01-26 | ANAB | -0.030% | -6.6% | 742 |
| PBYI@2012-10-19 | PBYI | -0.028% | -6.2% | 1751 |
| GCA@2005-09-23 | EVRI | -0.028% | -6.1% | 1070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00134 | 168.1% | -0.2253% | -4.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00082 | 230.9% | -0.1890% | -4.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00204 | 92.4% | 0.1881% | 4.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00167 | 112.4% | -0.1878% | -4.1% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00173 | -89.9% | 0.1552% | 3.4% | yes |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | 0.00184 | -78.8% | -0.1448% | -3.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00089 | 151.2% | 0.1339% | 2.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00117 | 114.4% | 0.1333% | 2.9% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00157 | 83.4% | 0.1308% | 2.9% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00179 | -72.0% | 0.1292% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.33 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **44,116**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
