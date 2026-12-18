# r2_fq29_cash_backing_3y__cfo

As the main score with operating cash flow instead of free cash flow (no capex): 12-quarter operating accruals (variant b).

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.61 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.57 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 74% / 13% / 19% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.11 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.06 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.00 |
| annual return, net of 5 bps | 0.55% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 0.23% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.55 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.65 | 0.55 |
| residual Sharpe after momentum and reversal | 0.61 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.42 |
| rank IC x 100 | 0.01 | -0.16 |
| IC t-stat | 0.11 | -1.48 |
| P&L t-stat, gross, unsmoothed | 2.06 | 1.74 |
| Sharpe, gross, best-net half-life | 0.61 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.32 |
| best-net half-life | 20 | 0 |
| style R² | 0.22 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.65 | **0.61** | 0.10 | -0.02 | 0.07 |
| unsmoothed (h0) | 0.65 | 0.61 | 0.10 | -0.02 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.04 | 0.23 | -0.02 | -0.00 | 0.12 | 0.20 | 0.00 | 0.02 | -0.01 | -0.24 | -0.24 | -0.34 | -0.19 | 0.19 | 0.22 | 0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.31 | 0.65 | 0.55% | 0.36% | 2.8% |
| 2 | 0.30 | 0.61 | 0.53% | 0.31% | 2.4% |
| 5 | 0.30 | 0.61 | 0.54% | 0.29% | 2.3% |
| 10 | 0.31 | 0.61 | 0.54% | 0.28% | 2.2% |
| 20 | 0.31 | 0.61 | 0.55% | 0.27% | 2.2% |
| 40 | 0.29 | 0.59 | 0.51% | 0.27% | 2.1% |
| 60 | 0.29 | 0.59 | 0.49% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.01 | -0.02 | -0.03 | -0.03 | -0.03 | -0.03 | -0.03 | -0.03 | -0.03 | -0.03 | -0.03 | -0.03 | -0.03 | -0.03 | -0.02 | -0.03 | -0.03 | -0.04 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | -0.40 | -0.86 | -0.40 | -0.86 | -0.23 | -0.63 |
| 2013 | -0.22 | 0.16 | -0.30 | 0.16 | -0.30 | -0.19 | -0.58 |
| 2014 | 0.47 | 1.84 | 1.44 | 1.84 | 1.44 | 1.75 | 1.40 |
| 2015 | -0.20 | 0.08 | -0.34 | 0.08 | -0.34 | 0.12 | -0.25 |
| 2016 | -0.07 | 0.83 | 0.52 | 0.83 | 0.52 | 0.79 | 0.51 |
| 2017 | 0.14 | 0.75 | 0.37 | 0.75 | 0.37 | 0.63 | 0.30 |
| 2018 | 0.74 | 2.20 | 1.87 | 2.20 | 1.87 | 2.18 | 1.89 |
| 2019 | -0.53 | -1.33 | -1.70 | -1.33 | -1.70 | -1.52 | -1.84 |
| 2020 | -0.16 | 0.33 | 0.08 | 0.33 | 0.08 | 0.39 | 0.18 |
| 2021 | 0.17 | 2.00 | 1.65 | 2.00 | 1.65 | 2.02 | 1.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.65

- Top 1% of name-days: 74% of the gross P&L (13% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 0.98% against 1.15%).
- Against the market: long side 0.97% a year (Sharpe 0.54), short side 0.21% (Sharpe 0.15; positive = its names lagged the market); long share 82%. Raw: long 8.82%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.06% | -0.06 | 0.33 |
| mid | 46% | 0.53% | 0.53 | 0.34 |
| high | 59% | 0.68% | 0.87 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.077% | 6.7% | 2426 |
| TTD@2016-09-21 | TTD | -0.064% | -5.6% | 1070 |
| DXCM@2005-04-14 | DXCM | 0.063% | 5.5% | 2432 |
| ZGNX@2010-11-23 | ZGNX | -0.056% | -4.9% | 1574 |
| IMMU@2004-01-02 |  | 0.050% | 4.4% | 926 |
| PANW@2012-07-20 | PANW | 0.049% | 4.3% | 2120 |
| FTNT@2009-11-18 | FTNT | 0.048% | 4.2% | 2429 |
| AMZN@2004-01-02 | AMZN | 0.047% | 4.1% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.047% | -4.1% | 1471 |
| ADPT@2014-06-25 | ADPT | 0.046% | 4.0% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00156 | 281.1% | 0.4389% | 3.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00169 | 199.7% | -0.3376% | -2.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00192 | 172.2% | -0.3307% | -2.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00149 | 168.1% | 0.2499% | 2.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00139 | 170.8% | -0.2376% | -2.1% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00249 | 86.9% | -0.2159% | -1.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00199 | 97.6% | -0.1944% | -1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00065 | 295.4% | 0.1906% | 1.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00190 | -92.8% | 0.1761% | 1.5% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00099 | 171.6% | -0.1697% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | 0.13 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **36,962**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
