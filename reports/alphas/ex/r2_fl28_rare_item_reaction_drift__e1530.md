# r2_fl28_rare_item_reaction_drift__e1530

FL28 rare-item reaction drift: sum over non-earnings 8-Ks of (u - 0.5) x z0, u the rank of the filing's item surprisal for the firm (rate = its sessions with the item over 756 sessions plus the universe's rate, over 4 years) among the prior 231 sessions' filings, z0 the industry-adjusted reaction from the close of t0-1 to 15:30 of t0 over its 63-session sigma, clipped at 3; entered at t0 (no one-day wait), held sessions t0 .. t0+9.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.19** |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.25 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.25 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 103% / 18% / 33% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.16 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.06 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.93 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.01 |
| Sharpe, net, traded one session later | -0.90 |
| Sharpe, net of the cost model ($100M) | -1.70 |
| annual return, net of 5 bps | -1.07% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.26% / 0.08% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.21 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | -0.02 | -0.05 |
| residual Sharpe after momentum and reversal | 0.25 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.29 |
| rank IC x 100 | 0.10 | 0.06 |
| IC t-stat | 1.16 | 0.74 |
| P&L t-stat, gross, unsmoothed | -0.06 | -0.16 |
| Sharpe, gross, best-net half-life | -0.17 | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.93 | -0.93 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.19 | **0.25** | -0.01 | -0.02 | 0.00 |
| unsmoothed (h0) | -0.02 | 0.01 | -0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.02 | -0.01 | 0.03 | -0.05 | -0.06 | -0.01 | 0.01 | -0.02 | -0.04 | 0.03 | 0.02 | 0.02 | 0.02 | -0.03 | 0.01 | -0.87 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.85 | -0.02 | -3.71% | 3.43% | 27.3% |
| 2 | -2.01 | 0.19 | -2.51% | 2.50% | 19.9% |
| 5 | -1.67 | 0.18 | -1.97% | 1.93% | 15.3% |
| 10 | -1.34 | 0.15 | -1.50% | 1.42% | 11.3% |
| 20 | -1.08 | 0.07 | -1.18% | 1.01% | 8.0% |
| 40 | -0.96 | -0.08 | -1.08% | 0.74% | 5.8% |
| 60 | -0.93 | -0.17 | -1.07% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.14 | 0.04 | 0.06 | 0.03 | 0.05 | -0.02 | 0.00 | 0.01 | 0.00 | 0.01 | -0.01 | -0.02 | 0.00 | -0.00 | 0.05 | 0.06 | 0.02 | 0.08 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | -0.93 | -3.24 | -0.95 | -3.96 | -2.11 | -2.98 |
| 2013 | 0.05 | 0.21 | -2.31 | -0.06 | -3.35 | 0.05 | -0.88 |
| 2014 | 0.06 | -0.12 | -2.91 | 0.01 | -3.62 | 0.48 | -0.42 |
| 2015 | -0.21 | -1.34 | -3.65 | -1.16 | -4.17 | -0.87 | -1.69 |
| 2016 | 0.49 | 1.36 | -0.89 | 1.06 | -1.88 | 0.29 | -0.51 |
| 2017 | -0.04 | 1.12 | -1.47 | 0.54 | -2.76 | -0.19 | -0.99 |
| 2018 | 0.25 | 2.11 | -0.15 | 0.97 | -1.88 | 1.23 | 0.39 |
| 2019 | 0.21 | -0.08 | -2.08 | 0.23 | -2.32 | -0.82 | -1.59 |
| 2020 | 0.24 | -0.04 | -1.73 | -0.22 | -2.38 | 0.28 | -0.27 |
| 2021 | -0.08 | -0.17 | -2.16 | -0.50 | -2.98 | -0.32 | -1.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.19

- Top 1% of name-days: 103% of the gross P&L (18% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.30% against 0.24%).
- Against the market: long side -0.27% a year (Sharpe -0.26), short side 0.52% (Sharpe 0.48; positive = its names lagged the market); long share -111%. Raw: long 7.59%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -98% | -0.23% | -0.28 | 0.30 |
| mid | 201% | 0.48% | 0.56 | 0.32 |
| high | -3% | -0.01% | -0.01 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.055% | 23.0% | 1340 |
| CHGO@2004-01-02 | BJRI | -0.051% | -21.2% | 2517 |
| NBR@2004-01-02 | NBR | -0.046% | -19.1% | 2078 |
| BBG@2004-12-10 | HPR | 0.041% | 17.3% | 1364 |
| CADE@2017-04-13 | CADE | 0.040% | 16.9% | 775 |
| ATW@2004-01-02 |  | 0.040% | 16.7% | 1469 |
| ARIA@2004-01-02 |  | -0.039% | -16.3% | 1257 |
| FSLR@2006-11-17 | FSLR | -0.039% | -16.2% | 2517 |
| GEB@2004-01-02 | INO | 0.038% | 15.8% | 1305 |
| LC@2014-12-11 | LC | 0.038% | 15.8% | 819 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00136 | 230.9% | 0.3130% | 13.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00206 | 130.4% | -0.2688% | -11.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00262 | -81.2% | 0.2128% | 9.0% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00236 | 87.7% | -0.2074% | -8.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00212 | 96.0% | -0.2034% | -8.6% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00243 | 81.4% | -0.1981% | -8.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00216 | 87.0% | 0.1883% | 7.9% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00220 | -85.4% | -0.1875% | -7.9% | yes |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.00229 | 81.6% | 0.1872% | 7.9% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00205 | 86.9% | 0.1778% | 7.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.02

- Top 1% of name-days: 153% of the gross P&L (19% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.01% against -0.03%).
- Against the market: long side -0.37% a year (Sharpe -0.33), short side 0.36% (Sharpe 0.31; positive = its names lagged the market); long share 2433%. Raw: long 7.49%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1132% | -0.31% | -0.34 | 0.30 |
| mid | -1664% | 0.45% | 0.49 | 0.32 |
| high | 632% | -0.17% | -0.21 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.052% | -191.3% | 1340 |
| NBR@2004-01-02 | NBR | -0.050% | 184.7% | 2078 |
| CHGO@2004-01-02 | BJRI | -0.049% | 181.0% | 2517 |
| CADE@2017-04-13 | CADE | 0.046% | -170.0% | 775 |
| FOLD@2007-05-31 | FOLD | 0.044% | -164.3% | 1783 |
| FSLR@2006-11-17 | FSLR | -0.044% | 161.5% | 2517 |
| NAV@2004-01-02 |  | 0.041% | -152.5% | 2411 |
| CDIS@2004-01-02 | HLX | -0.041% | 152.0% | 1968 |
| RUTH@2005-08-09 | RUTH | -0.039% | 143.9% | 756 |
| ATW@2004-01-02 |  | 0.038% | -139.1% | 1469 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00139 | 230.9% | 0.3219% | -119.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00196 | 130.4% | -0.2562% | 94.8% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00252 | 81.4% | -0.2053% | 75.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00252 | -81.2% | 0.2048% | -75.8% | yes |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00194 | 96.0% | -0.1859% | 68.8% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00208 | 87.0% | 0.1814% | -67.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00202 | 87.7% | -0.1773% | 65.6% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.00210 | 81.6% | 0.1710% | -63.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00173 | 95.2% | 0.1645% | -60.9% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00184 | -85.4% | -0.1573% | 58.2% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.11 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **22,458**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
