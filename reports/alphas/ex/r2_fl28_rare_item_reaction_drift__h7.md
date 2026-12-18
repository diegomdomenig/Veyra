# r2_fl28_rare_item_reaction_drift__h7

FL28 rare-item reaction drift: sum over non-earnings 8-Ks of (u - 0.5) x z0, u the rank of the filing's item surprisal for the firm (rate = its sessions with the item over 756 sessions plus the universe's rate, over 4 years) among the prior 231 sessions' filings, z0 the industry-adjusted day-0 reaction over its 63-session sigma, clipped at 3; held sessions t0+1 .. t0+7.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.57 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.57 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 98% / 17% / 14% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.55 |
| IC t-stat (Newey-West, 10 lags) | 1.88 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 82% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.69 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.60 |
| Sharpe, net, traded one session later | -0.71 |
| Sharpe, net of the cost model ($100M) | -1.55 |
| annual return, net of 5 bps | -0.80% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.08% / 0.21% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.49 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.26 | 0.18 |
| residual Sharpe after momentum and reversal | 0.57 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.56 |
| rank IC x 100 | 0.17 | 0.08 |
| IC t-stat | 1.88 | 0.97 |
| P&L t-stat, gross, unsmoothed | 0.81 | 0.57 |
| Sharpe, gross, best-net half-life | 0.11 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.69 | -0.70 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.50 | **0.57** | -0.01 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.26 | 0.35 | -0.00 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.01 | 0.00 | 0.01 | -0.04 | -0.07 | -0.01 | 0.03 | -0.02 | -0.03 | 0.00 | 0.03 | 0.01 | 0.02 | -0.03 | 0.01 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.96 | 0.26 | -4.43% | 4.57% | 36.3% |
| 2 | -2.11 | 0.49 | -2.86% | 3.27% | 26.0% |
| 5 | -1.60 | 0.50 | -1.98% | 2.34% | 18.6% |
| 10 | -1.18 | 0.45 | -1.36% | 1.63% | 12.9% |
| 20 | -0.86 | 0.35 | -0.97% | 1.11% | 8.8% |
| 40 | -0.73 | 0.19 | -0.83% | 0.80% | 6.4% |
| 60 | -0.69 | 0.11 | -0.80% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.02 | 0.13 | 0.12 | 0.11 | 0.04 | 0.02 | 0.10 | 0.05 | 0.01 | -0.07 | -0.05 | -0.15 | -0.07 | -0.06 | 0.01 | -0.01 | 0.07 | 0.12 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | -0.64 | -3.05 | -0.52 | -4.26 | -2.22 | -3.19 |
| 2013 | -0.14 | 0.88 | -1.60 | 0.22 | -3.82 | 0.54 | -0.43 |
| 2014 | 0.47 | 0.57 | -2.15 | 0.21 | -4.24 | 0.81 | -0.11 |
| 2015 | -0.49 | -1.24 | -3.48 | -1.23 | -4.93 | -0.53 | -1.38 |
| 2016 | 0.35 | 1.08 | -1.06 | 0.62 | -2.65 | -0.06 | -0.89 |
| 2017 | 0.15 | 0.52 | -1.82 | -0.32 | -4.04 | 0.35 | -0.54 |
| 2018 | -0.03 | 3.01 | 0.99 | 1.97 | -1.20 | 1.28 | 0.43 |
| 2019 | 0.54 | -0.49 | -2.48 | 0.02 | -3.18 | -1.04 | -1.86 |
| 2020 | 0.54 | 0.89 | -0.63 | 1.18 | -0.93 | 0.83 | 0.28 |
| 2021 | 0.32 | 0.12 | -1.82 | -0.36 | -3.28 | 0.51 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.50

- Top 1% of name-days: 98% of the gross P&L (17% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 0.68% against 0.61%).
- Against the market: long side -0.08% a year (Sharpe -0.08), short side 0.68% (Sharpe 0.66; positive = its names lagged the market); long share -14%. Raw: long 7.77%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.10% | -0.12 | 0.30 |
| mid | 114% | 0.70% | 0.85 | 0.32 |
| high | 2% | 0.01% | 0.02 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.057% | 9.3% | 1340 |
| LXU@2004-01-02 | LXU | -0.049% | -8.1% | 1592 |
| TRN@2004-01-02 | TRN | 0.046% | 7.6% | 2517 |
| ARIA@2004-01-02 |  | -0.044% | -7.2% | 1257 |
| ADS@2004-01-02 | ADS | -0.043% | -7.0% | 2517 |
| HOC@2004-01-02 | HFC | -0.043% | -7.0% | 2517 |
| GEB@2004-01-02 | INO | 0.043% | 7.0% | 1305 |
| CADE@2017-04-13 | CADE | 0.041% | 6.7% | 775 |
| LCI@2004-01-02 | LCI | 0.038% | 6.2% | 1639 |
| HAL@2004-01-02 | HAL | 0.038% | 6.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00210 | 130.4% | -0.2733% | -4.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00109 | 230.9% | 0.2528% | 4.1% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00295 | -85.4% | -0.2518% | -4.1% | yes |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.00271 | 81.6% | 0.2213% | 3.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00125 | 172.2% | -0.2149% | -3.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00238 | 87.0% | 0.2074% | 3.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00253 | -81.2% | 0.2055% | 3.4% | yes |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00218 | 92.6% | -0.2023% | -3.3% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00233 | 86.9% | 0.2023% | 3.3% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | 0.00323 | 56.9% | 0.1836% | 3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: 176% of the gross P&L (22% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.43% against 0.39%).
- Against the market: long side -0.13% a year (Sharpe -0.10), short side 0.53% (Sharpe 0.41; positive = its names lagged the market); long share -32%. Raw: long 7.70%, short -7.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.02% | -0.02 | 0.30 |
| mid | 53% | 0.21% | 0.21 | 0.32 |
| high | 52% | 0.20% | 0.22 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PATK@2004-01-02 | PATK | -0.065% | -16.5% | 1491 |
| ZGNX@2010-11-23 | ZGNX | -0.061% | -15.5% | 1574 |
| OKE@2004-01-02 | OKE | 0.057% | 14.7% | 2517 |
| RCL@2004-01-02 | RCL | 0.057% | 14.6% | 2517 |
| SABR@2014-04-17 | SABR | -0.055% | -14.1% | 1701 |
| NXST@2004-01-02 | NXST | -0.051% | -13.0% | 2162 |
| ABFS@2004-01-02 | ARCB | 0.051% | 13.0% | 2517 |
| LBTYK@2005-09-07 | LBTYK | 0.050% | 12.9% | 1824 |
| TLRY@2018-07-19 | TLRY | 0.050% | 12.9% | 588 |
| MNTA@2004-06-22 |  | 0.047% | 12.1% | 2224 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00269 | 172.2% | -0.4635% | -11.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00178 | 230.9% | 0.4110% | 10.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00259 | 130.4% | -0.3375% | -8.7% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00281 | 87.0% | 0.2443% | 6.3% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | -0.00353 | 66.3% | -0.2342% | -6.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00284 | -81.2% | 0.2309% | 5.9% | yes |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.00251 | 81.6% | 0.2046% | 5.2% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00234 | -85.4% | -0.1995% | -5.1% | yes |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00343 | 57.0% | 0.1955% | 5.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00258 | 74.6% | -0.1926% | -4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.11 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **22,808**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
