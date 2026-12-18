# r2_pm59_seasonality_resid__ctrl_raw_y2to4

Control: old seasonality shape over years 2-4 (as seasonality_4y): mean raw window return.

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.24 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.40 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -107% / 13% / -14% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.34 |
| IC t-stat (Newey-West, 10 lags) | 4.04 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 4.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.99 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.06 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -0.81% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.06% / -0.03% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.33 | 0.27 |
| residual Sharpe after momentum and reversal | 0.24 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.32 |
| rank IC x 100 | 0.36 | 0.37 |
| IC t-stat | 4.04 | 3.35 |
| P&L t-stat, gross, unsmoothed | 0.99 | 0.85 |
| Sharpe, gross, best-net half-life | 0.02 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 | -0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.37 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.33 | **0.24** | 0.05 | 0.02 | 0.02 |
| unsmoothed (h0) | 0.33 | 0.24 | 0.05 | 0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.09 | 0.07 | 0.09 | -0.03 | -0.06 | 0.29 | 0.02 | 0.52 | 0.02 | -0.30 | -0.34 | -0.20 | -0.24 | 0.25 | 0.37 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.06 | 0.33 | -3.41% | 3.70% | 29.4% |
| 2 | -0.94 | 0.22 | -1.62% | 1.75% | 13.9% |
| 5 | -0.68 | 0.18 | -1.22% | 1.29% | 10.2% |
| 10 | -0.58 | 0.10 | -1.09% | 1.04% | 8.2% |
| 20 | -0.50 | 0.04 | -1.01% | 0.83% | 6.6% |
| 40 | -0.42 | 0.01 | -0.90% | 0.67% | 5.3% |
| 60 | -0.36 | 0.02 | -0.81% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.26 | 0.24 | 0.16 | 0.12 | 0.15 | 0.13 | 0.11 | 0.11 | 0.08 | 0.06 | 0.08 | 0.06 | 0.03 | -0.00 | -0.01 | -0.01 | -0.07 | -0.08 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 2.00 | -1.43 | 2.00 | -1.43 | 0.57 | 0.02 |
| 2013 | 0.32 | 0.78 | -2.88 | 0.78 | -2.88 | -1.52 | -2.15 |
| 2014 | 0.12 | -0.06 | -2.87 | -0.06 | -2.87 | 0.31 | -0.22 |
| 2015 | 0.94 | 3.04 | 0.37 | 3.04 | 0.37 | 1.47 | 1.00 |
| 2016 | 0.71 | 1.17 | -1.13 | 1.17 | -1.13 | -1.75 | -2.12 |
| 2017 | 1.03 | 2.49 | -0.07 | 2.49 | -0.07 | -0.50 | -0.95 |
| 2018 | 0.21 | 0.35 | -2.12 | 0.35 | -2.12 | -0.76 | -1.21 |
| 2019 | -0.04 | -1.02 | -3.57 | -1.02 | -3.57 | -0.10 | -0.48 |
| 2020 | 0.18 | -0.55 | -2.30 | -0.55 | -2.30 | 1.68 | 1.41 |
| 2021 | -0.36 | -2.47 | -4.25 | -2.47 | -4.25 | -0.20 | -0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.33

- Top 1% of name-days: -107% of the gross P&L (13% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.63% against 0.54%).
- Against the market: long side 0.50% a year (Sharpe 0.46), short side 0.03% (Sharpe 0.03; positive = its names lagged the market); long share 94%. Raw: long 8.37%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.24% | 0.26 | 0.36 |
| mid | 42% | 0.23% | 0.25 | 0.33 |
| high | 14% | 0.08% | 0.10 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.052% | -9.5% | 2285 |
| W@2014-10-02 | W | 0.044% | 8.1% | 1073 |
| WATT@2014-03-28 | WATT | -0.041% | -7.6% | 551 |
| TGTX@2013-05-30 | TGTX | -0.034% | -6.2% | 1249 |
| DXCM@2005-04-14 | DXCM | 0.033% | 6.1% | 2517 |
| PAMT@2012-03-22 | HEAR | 0.032% | 5.8% | 882 |
| ITEK@2015-02-18 | RCKT | -0.031% | -5.8% | 483 |
| AMHC@2004-01-02 | TVTY | 0.031% | 5.8% | 2517 |
| AAVL@2014-07-31 | ADVM | -0.030% | -5.5% | 441 |
| MBI@2004-01-02 | MBI | -0.029% | -5.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00190 | 168.1% | -0.3200% | -5.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00074 | 230.9% | 0.1716% | 3.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00098 | 172.2% | 0.1690% | 3.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00095 | 170.8% | 0.1621% | 3.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00107 | 145.0% | -0.1557% | -2.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00119 | 124.5% | 0.1479% | 2.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00139 | 98.0% | -0.1360% | -2.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00116 | 114.4% | 0.1325% | 2.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00126 | 103.9% | -0.1315% | -2.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00093 | 140.1% | 0.1302% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.28 | 0.44 |

## Trials

Trials in this window, every evaluation counted: **46,706**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
