# r2_pm1_resid_mom_beta__skip5

T-stat of the residual over t-252..t-6: one-week skip.

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.08 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.38 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -78% / 13% / 23% |
| rank IC (1 session ahead), mean | 0.0084 |
| IC information ratio, annualised | 1.27 |
| IC t-stat (Newey-West, 10 lags) | 4.09 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0084 / 4.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 1.13% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / 0.71% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.11 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.25 | 0.02 |
| residual Sharpe after momentum and reversal | 0.08 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.12 |
| rank IC x 100 | 0.84 | 0.97 |
| IC t-stat | 4.09 | 3.65 |
| P&L t-stat, gross, unsmoothed | 0.81 | 0.06 |
| Sharpe, gross, best-net half-life | 0.38 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.91 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.38 | **0.08** | 0.94 | -0.01 | 0.91 |
| unsmoothed (h0) | 0.25 | -0.17 | 0.99 | -0.12 | 0.94 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.14 | 0.19 | 0.02 | -0.03 | -0.01 | 0.92 | -0.01 | 0.46 | 0.13 | -0.37 | -0.41 | -0.29 | -0.34 | 0.31 | 0.91 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.25 | -0.30% | 1.20% | 9.5% |
| 2 | 0.06 | 0.24 | 0.29% | 0.59% | 4.6% |
| 5 | 0.11 | 0.26 | 0.53% | 0.44% | 3.5% |
| 10 | 0.15 | 0.29 | 0.70% | 0.37% | 2.9% |
| 20 | 0.18 | 0.31 | 0.84% | 0.33% | 2.6% |
| 40 | 0.22 | 0.34 | 0.98% | 0.30% | 2.4% |
| 60 | 0.25 | 0.38 | 1.13% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.84 | 0.83 | 0.82 | 0.83 | 0.83 | 0.83 | 0.84 | 0.85 | 0.84 | 0.83 | 0.83 | 0.84 | 0.83 | 0.83 | 0.84 | 0.86 | 0.86 | 0.86 | 0.86 | 0.85 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.63 | 0.44 | 0.27 | 0.10 | -0.33 | 0.44 | 0.27 |
| 2013 | 0.62 | 0.77 | 0.58 | 0.78 | 0.29 | 0.77 | 0.58 |
| 2014 | 0.54 | 0.45 | 0.25 | 0.60 | 0.12 | 0.45 | 0.25 |
| 2015 | 2.34 | 1.52 | 1.41 | 1.47 | 1.22 | 1.52 | 1.41 |
| 2016 | -0.24 | -1.46 | -1.59 | -1.57 | -1.95 | -1.46 | -1.59 |
| 2017 | 1.01 | 0.75 | 0.60 | 0.73 | 0.33 | 0.75 | 0.60 |
| 2018 | 1.26 | 0.57 | 0.42 | 0.92 | 0.58 | 0.57 | 0.42 |
| 2019 | -0.08 | -0.45 | -0.57 | -0.83 | -1.14 | -0.45 | -0.57 |
| 2020 | 1.17 | 0.55 | 0.46 | -0.05 | -0.23 | 0.55 | 0.46 |
| 2021 | 1.14 | 0.81 | 0.69 | 0.76 | 0.41 | 0.81 | 0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.38

- Top 1% of name-days: -78% of the gross P&L (13% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.68% against 1.68%).
- Against the market: long side 0.97% a year (Sharpe 0.39), short side 0.71% (Sharpe 0.33; positive = its names lagged the market); long share 58%. Raw: long 8.84%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.16% | 0.12 | 0.32 |
| mid | 63% | 1.06% | 0.56 | 0.34 |
| high | 28% | 0.46% | 0.24 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.043% | 2.6% | 989 |
| AXSM@2015-11-19 | AXSM | 0.042% | 2.5% | 695 |
| WLT@2004-01-02 | WLT | 0.039% | 2.4% | 670 |
| SHOP@2015-05-21 | SHOP | 0.039% | 2.3% | 1407 |
| NVDA@2004-01-02 | NVDA | 0.039% | 2.3% | 2517 |
| PCYC@2004-01-02 |  | 0.038% | 2.3% | 857 |
| BCEI@2011-12-15 |  | 0.038% | 2.3% | 1590 |
| SDRL@2010-04-15 | SDRL | 0.038% | 2.3% | 1151 |
| AMD@2004-01-02 | AMD | 0.037% | 2.2% | 1532 |
| FLGT@2016-09-29 | FLGT | 0.034% | 2.0% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00211 | 140.1% | 0.2958% | 1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00154 | 145.0% | 0.2238% | 1.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00217 | -81.2% | -0.1764% | -1.1% | yes |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00087 | 199.7% | 0.1745% | 1.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00185 | 85.8% | -0.1588% | -0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00066 | 230.9% | -0.1533% | -0.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00175 | 87.3% | 0.1530% | 0.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00204 | 70.5% | 0.1440% | 0.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00142 | 97.6% | -0.1386% | -0.8% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00135 | 101.1% | 0.1364% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: -166% of the gross P&L (13% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 1.08% against 1.15%).
- Against the market: long side 0.82% a year (Sharpe 0.33), short side 0.33% (Sharpe 0.14; positive = its names lagged the market); long share 71%. Raw: long 8.69%, short -7.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.04% | -0.03 | 0.32 |
| mid | 76% | 0.87% | 0.47 | 0.34 |
| high | 27% | 0.31% | 0.15 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.039% | 3.4% | 2517 |
| AXSM@2015-11-19 | AXSM | 0.038% | 3.3% | 695 |
| TGTX@2013-05-30 | TGTX | 0.037% | 3.2% | 1579 |
| SDRL@2010-04-15 | SDRL | 0.035% | 3.0% | 1151 |
| PCYC@2004-01-02 |  | 0.035% | 3.0% | 857 |
| SCST@2004-01-02 | SAIA | 0.034% | 3.0% | 2517 |
| WLT@2004-01-02 | WLT | 0.034% | 3.0% | 670 |
| BCEI@2011-12-15 |  | 0.033% | 2.9% | 1590 |
| AEGR@2010-10-22 | AEGR | 0.033% | 2.9% | 817 |
| ENPH@2012-03-30 | ENPH | 0.032% | 2.8% | 989 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00174 | 140.1% | 0.2433% | 2.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00129 | 145.0% | 0.1872% | 1.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00139 | 130.0% | -0.1811% | -1.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00077 | 199.7% | 0.1539% | 1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00066 | 230.9% | -0.1535% | -1.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00171 | -81.2% | -0.1386% | -1.2% | yes |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00141 | 97.6% | -0.1376% | -1.2% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00181 | 70.5% | 0.1280% | 1.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00043 | 281.1% | 0.1204% | 1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00069 | 171.6% | -0.1188% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.59 | 0.88 | 1.12 |

## Trials

Trials in this window, every evaluation counted: **8,220**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
