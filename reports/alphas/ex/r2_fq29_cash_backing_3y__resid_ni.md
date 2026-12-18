# r2_fq29_cash_backing_3y__resid_ni

Rank of the main score less its fit on the rank of 12-quarter net income / assets: cash backing at equal profitability.

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.11** |
| Sharpe, gross, unsmoothed | 1.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.19 / 1.19 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.14 / 1.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.14 |
| IC t-stat (Newey-West, 10 lags) | 3.61 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 3.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.41 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.73 |
| Sharpe, net, traded one session later | 0.69 |
| Sharpe, net of the cost model ($100M) | 0.30 |
| annual return, net of 5 bps | 1.09% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 0.94% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 0.93 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.11 | 0.93 |
| residual Sharpe after momentum and reversal | 1.19 | 1.14 |
| Sharpe, gross, returns clipped at ±30% | 1.14 | 0.95 |
| rank IC x 100 | 0.26 | 0.29 |
| IC t-stat | 3.61 | 3.72 |
| P&L t-stat, gross, unsmoothed | 3.41 | 2.90 |
| Sharpe, gross, best-net half-life | 1.11 | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.73 | 0.60 |
| best-net half-life | 0 | 0 |
| style R² | 0.14 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.11 | **1.19** | 0.07 | -0.06 | 0.07 |
| unsmoothed (h0) | 1.11 | 1.19 | 0.07 | -0.06 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.11 | 0.02 | 0.01 | 0.01 | -0.01 | 0.14 | 0.15 | -0.04 | 0.04 | -0.14 | -0.27 | -0.19 | -0.16 | 0.06 | 0.14 | 1.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.73 | 1.11 | 1.09% | 0.33% | 2.6% |
| 2 | 0.69 | 1.05 | 1.04% | 0.29% | 2.3% |
| 5 | 0.68 | 1.03 | 1.02% | 0.28% | 2.2% |
| 10 | 0.67 | 1.02 | 1.00% | 0.27% | 2.1% |
| 20 | 0.66 | 1.00 | 0.98% | 0.26% | 2.1% |
| 40 | 0.62 | 0.95 | 0.92% | 0.26% | 2.1% |
| 60 | 0.58 | 0.92 | 0.87% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.24 | 0.23 | 0.22 | 0.22 | 0.22 | 0.22 | 0.21 | 0.22 | 0.21 | 0.21 | 0.21 | 0.21 | 0.21 | 0.21 | 0.22 | 0.22 | 0.22 | 0.21 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 0.71 | 0.22 | 0.71 | 0.22 | 0.71 | 0.22 |
| 2013 | 0.03 | 0.20 | -0.29 | 0.20 | -0.29 | 0.20 | -0.29 |
| 2014 | 0.48 | 1.60 | 1.19 | 1.60 | 1.19 | 1.60 | 1.19 |
| 2015 | 0.42 | 2.35 | 1.92 | 2.35 | 1.92 | 2.35 | 1.92 |
| 2016 | 0.09 | 0.54 | 0.19 | 0.54 | 0.19 | 0.54 | 0.19 |
| 2017 | 0.39 | 0.77 | 0.35 | 0.77 | 0.35 | 0.77 | 0.35 |
| 2018 | 0.72 | 2.53 | 2.16 | 2.53 | 2.16 | 2.53 | 2.16 |
| 2019 | -0.11 | -0.76 | -1.17 | -0.76 | -1.17 | -0.76 | -1.17 |
| 2020 | -0.21 | -0.13 | -0.49 | -0.13 | -0.49 | -0.13 | -0.49 |
| 2021 | 0.61 | 3.13 | 2.82 | 3.13 | 2.82 | 3.13 | 2.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.11

- Top 1% of name-days: 33% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 1.64% against 1.66%).
- Against the market: long side 0.73% a year (Sharpe 0.54), short side 0.94% (Sharpe 0.70; positive = its names lagged the market); long share 44%. Raw: long 8.59%, short -6.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.42% | 0.48 | 0.33 |
| mid | 32% | 0.53% | 0.61 | 0.33 |
| high | 43% | 0.71% | 0.96 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.077% | 4.6% | 2517 |
| MED@2004-01-02 | MED | 0.063% | 3.8% | 2426 |
| EXAS@2004-01-02 | EXAS | -0.056% | -3.4% | 2430 |
| TSLA@2010-06-29 | TSLA | -0.055% | -3.3% | 2426 |
| ZGNX@2010-11-23 | ZGNX | -0.047% | -2.8% | 1574 |
| TTD@2016-09-21 | TTD | -0.047% | -2.8% | 1070 |
| NVDA@2004-01-02 | NVDA | 0.045% | 2.7% | 2517 |
| CRC@2014-12-01 | CRC | 0.044% | 2.7% | 943 |
| BOOT@2014-10-30 | BOOT | -0.044% | -2.6% | 1471 |
| FTNT@2009-11-18 | FTNT | 0.042% | 2.5% | 2429 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00113 | 281.1% | 0.3173% | 1.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00150 | 199.7% | -0.2999% | -1.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00159 | 172.2% | -0.2746% | -1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00146 | 170.8% | -0.2494% | -1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00136 | 171.6% | -0.2327% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00090 | 230.9% | -0.2068% | -1.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00204 | 97.6% | -0.1990% | -1.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00148 | 130.4% | -0.1930% | -1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00063 | 295.4% | 0.1855% | 1.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00122 | 146.0% | -0.1778% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.25 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **52,432**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
