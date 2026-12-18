# r2_pm42_signed_volume_co__raw

Main with the sign of the plain monthly return (not industry-relative).

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.16 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.38 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -46% / 14% / 20% |
| rank IC (1 session ahead), mean | 0.0061 |
| IC information ratio, annualised | 1.26 |
| IC t-stat (Newey-West, 10 lags) | 4.02 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0061 / 4.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 1.05% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / 0.69% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.31 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.35 | 0.26 |
| residual Sharpe after momentum and reversal | 0.16 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.32 |
| rank IC x 100 | 0.61 | 0.83 |
| IC t-stat | 4.02 | 4.19 |
| P&L t-stat, gross, unsmoothed | 1.12 | 0.81 |
| Sharpe, gross, best-net half-life | 0.41 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.90 | 0.88 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.41 | **0.16** | 0.88 | -0.00 | 0.92 |
| unsmoothed (h0) | 0.35 | 0.03 | 0.69 | -0.01 | 0.89 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.13 | 0.19 | 0.01 | -0.04 | 0.02 | 0.92 | -0.02 | 0.39 | 0.15 | -0.35 | -0.37 | -0.29 | -0.30 | 0.28 | 0.90 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.92 | 0.35 | -6.36% | 7.28% | 57.8% |
| 2 | -0.38 | 0.35 | -1.45% | 2.54% | 20.2% |
| 5 | -0.03 | 0.36 | -0.13% | 1.32% | 10.5% |
| 10 | 0.11 | 0.37 | 0.44% | 0.80% | 6.3% |
| 20 | 0.18 | 0.37 | 0.74% | 0.53% | 4.2% |
| 40 | 0.22 | 0.38 | 0.92% | 0.40% | 3.2% |
| 60 | 0.25 | 0.41 | 1.05% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.61 | 0.59 | 0.63 | 0.61 | 0.57 | 0.57 | 0.59 | 0.54 | 0.58 | 0.60 | 0.57 | 0.61 | 0.62 | 0.63 | 0.58 | 0.59 | 0.60 | 0.59 | 0.61 | 0.62 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 0.33 | 0.13 | -0.17 | -3.34 | 0.33 | 0.13 |
| 2013 | 0.49 | 0.44 | 0.21 | 0.33 | -2.97 | 0.44 | 0.21 |
| 2014 | 0.44 | -0.19 | -0.44 | 0.23 | -3.16 | -0.19 | -0.44 |
| 2015 | 1.32 | 1.26 | 1.13 | 0.92 | -0.99 | 1.26 | 1.13 |
| 2016 | -0.09 | -1.25 | -1.41 | -0.78 | -3.52 | -1.25 | -1.41 |
| 2017 | 0.81 | 1.25 | 1.08 | 0.95 | -1.52 | 1.25 | 1.08 |
| 2018 | 0.84 | 0.55 | 0.39 | 0.93 | -1.45 | 0.55 | 0.39 |
| 2019 | 0.36 | -0.16 | -0.30 | -0.16 | -2.37 | -0.16 | -0.30 |
| 2020 | 0.74 | 0.49 | 0.38 | 0.10 | -1.38 | 0.49 | 0.38 |
| 2021 | 0.98 | 1.15 | 1.01 | 1.15 | -1.05 | 1.15 | 1.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.41

- Top 1% of name-days: -46% of the gross P&L (14% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.53% against 1.67%).
- Against the market: long side 1.00% a year (Sharpe 0.40), short side 0.69% (Sharpe 0.37; positive = its names lagged the market); long share 59%. Raw: long 8.85%, short -7.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.10% | 0.08 | 0.33 |
| mid | 62% | 1.03% | 0.58 | 0.35 |
| high | 32% | 0.54% | 0.29 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.070% | 4.2% | 695 |
| AVII@2004-01-02 | SRPT | 0.069% | 4.1% | 2328 |
| NVAX@2004-01-02 | NVAX | 0.061% | 3.7% | 985 |
| INHX@2004-06-04 |  | 0.053% | 3.1% | 40 |
| PCYC@2004-01-02 |  | 0.047% | 2.8% | 857 |
| MOXC@2016-11-15 | MOXC | -0.039% | -2.3% | 85 |
| SHOP@2015-05-21 | SHOP | 0.039% | 2.3% | 1407 |
| AEGR@2010-10-22 | AEGR | 0.038% | 2.3% | 817 |
| NVDA@2004-01-02 | NVDA | 0.038% | 2.3% | 2517 |
| BVSN@2004-01-02 | BVSN | -0.038% | -2.3% | 231 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00265 | 199.7% | 0.5302% | 3.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00358 | 140.1% | 0.5011% | 3.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00158 | 145.0% | 0.2285% | 1.4% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00286 | 70.5% | 0.2015% | 1.2% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00185 | 103.9% | 0.1920% | 1.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00172 | 110.5% | 0.1903% | 1.1% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00186 | -91.8% | -0.1711% | -1.0% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00074 | 230.9% | -0.1708% | -1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00099 | 170.8% | -0.1698% | -1.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00195 | 85.8% | -0.1677% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.35

- Top 1% of name-days: -66% of the gross P&L (13% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 1.06% against 1.17%).
- Against the market: long side 0.76% a year (Sharpe 0.40), short side 0.43% (Sharpe 0.28; positive = its names lagged the market); long share 63%. Raw: long 8.61%, short -7.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.08% | -0.07 | 0.33 |
| mid | 72% | 0.84% | 0.58 | 0.34 |
| high | 35% | 0.40% | 0.27 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.050% | 4.3% | 2285 |
| AVII@2004-01-02 | SRPT | 0.044% | 3.7% | 2328 |
| AXSM@2015-11-19 | AXSM | 0.038% | 3.2% | 695 |
| PCYC@2004-01-02 |  | 0.035% | 3.0% | 857 |
| AEGR@2010-10-22 | AEGR | 0.034% | 2.9% | 817 |
| PBYI@2012-10-19 | PBYI | -0.034% | -2.9% | 1951 |
| INHX@2004-06-04 |  | 0.034% | 2.9% | 40 |
| MBI@2004-01-02 | MBI | -0.033% | -2.8% | 2517 |
| APPY@2007-08-28 | RIOT | -0.032% | -2.7% | 439 |
| NVAX@2004-01-02 | NVAX | 0.031% | 2.7% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00186 | 199.7% | 0.3721% | 3.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00232 | 140.1% | 0.3247% | 2.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00098 | 295.4% | -0.2906% | -2.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00159 | 130.0% | -0.2068% | -1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00111 | 145.0% | 0.1609% | 1.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00162 | 95.2% | 0.1543% | 1.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00171 | -81.2% | -0.1387% | -1.2% | yes |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00118 | 110.5% | 0.1305% | 1.1% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00145 | -89.9% | 0.1302% | 1.1% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00056 | 230.9% | -0.1294% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.73 | 0.70 |

## Trials

Trials in this window, every evaluation counted: **36,290**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
