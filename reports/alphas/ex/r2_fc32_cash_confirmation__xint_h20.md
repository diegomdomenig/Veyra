# r2_fc32_cash_confirmation__xint_h20

__xint held 20 sessions from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.13** |
| Sharpe, gross, unsmoothed | -0.29 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.22 / -0.23 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.08 / -0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 269% / 14% / 97% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.59 |
| IC t-stat (Newey-West, 10 lags) | -1.87 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0015 / -1.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.96 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.46 |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -0.97 |
| annual return, net of 5 bps | -0.53% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.31% / -0.14% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.20 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.29 | -0.13 |
| residual Sharpe after momentum and reversal | 0.22 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | 0.13 |
| rank IC x 100 | -0.08 | -0.08 |
| IC t-stat | -1.87 | -1.87 |
| P&L t-stat, gross, unsmoothed | -0.96 | -0.45 |
| Sharpe, gross, best-net half-life | 0.13 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 | -0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.13 | **0.22** | -0.04 | -0.01 | 0.02 |
| unsmoothed (h0) | -0.29 | -0.23 | -0.01 | -0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.02 | -0.00 | -0.00 | -0.04 | -0.00 | -0.09 | 0.05 | -0.02 | -0.05 | 0.11 | 0.09 | 0.04 | 0.06 | -0.09 | 0.03 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.83 | -0.29 | -4.48% | 3.54% | 28.1% |
| 2 | -1.10 | 0.03 | -2.31% | 2.13% | 16.9% |
| 5 | -1.00 | 0.06 | -1.45% | 1.29% | 10.2% |
| 10 | -1.06 | -0.11 | -1.19% | 0.82% | 6.5% |
| 20 | -0.80 | -0.03 | -0.85% | 0.57% | 4.5% |
| 40 | -0.56 | 0.09 | -0.61% | 0.47% | 3.7% |
| 60 | -0.46 | 0.13 | -0.53% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.03 | -0.05 | -0.04 | -0.05 | -0.06 | -0.07 | -0.09 | -0.11 | -0.10 | -0.10 | -0.06 | -0.01 | -0.01 | 0.00 | 0.00 | -0.01 | 0.01 | 0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 0.20 | -0.31 | 1.08 | -0.81 | 0.20 | -0.31 |
| 2013 | -0.08 | 0.04 | -0.67 | 0.11 | -1.90 | 0.04 | -0.67 |
| 2014 | -0.08 | -1.72 | -2.38 | -0.95 | -2.73 | -1.72 | -2.38 |
| 2015 | 0.03 | -0.28 | -0.90 | 1.00 | -0.86 | -0.28 | -0.90 |
| 2016 | -0.54 | 0.33 | -0.28 | -1.82 | -3.39 | 0.33 | -0.28 |
| 2017 | -0.23 | 0.44 | -0.18 | -0.96 | -2.35 | 0.44 | -0.18 |
| 2018 | 0.03 | -0.18 | -0.81 | -0.25 | -1.86 | -0.18 | -0.81 |
| 2019 | -0.26 | -0.24 | -0.84 | -0.80 | -2.39 | -0.24 | -0.84 |
| 2020 | 0.17 | 1.64 | 1.13 | 0.60 | -0.57 | 1.64 | 1.13 |
| 2021 | 0.03 | 0.26 | -0.32 | -0.47 | -1.83 | 0.26 | -0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.13

- Top 1% of name-days: 269% of the gross P&L (14% of the absolute contributions); top 10 names: 97%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.09% against 0.15%).
- Against the market: long side 0.31% a year (Sharpe 0.34), short side -0.14% (Sharpe -0.15; positive = its names lagged the market); long share 182%. Raw: long 8.17%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 128% | 0.19% | 0.26 | 0.30 |
| mid | -173% | -0.26% | -0.33 | 0.32 |
| high | 145% | 0.22% | 0.31 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.059% | 39.5% | 2259 |
| NVAX@2004-01-02 | NVAX | 0.053% | 35.5% | 925 |
| EDMC@2009-10-02 | EDMC | 0.049% | 33.0% | 109 |
| AXSM@2015-11-19 | AXSM | 0.043% | 29.2% | 695 |
| DVAX@2004-02-19 | DVAX | 0.043% | 29.2% | 991 |
| AAPL@2004-01-02 | AAPL | 0.041% | 27.9% | 2517 |
| SGRY@2015-10-01 | SGRY | -0.040% | -26.6% | 454 |
| MW@2004-01-02 | TLRD | -0.036% | -24.3% | 1948 |
| FOSL@2004-01-02 | FOSL | -0.035% | -23.9% | 1586 |
| OMI@2004-01-02 | OMI | -0.034% | -22.9% | 2218 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00342 | 87.3% | -0.2985% | -20.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00150 | 114.4% | -0.1721% | -11.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00111 | 134.8% | 0.1497% | 10.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00087 | 170.8% | 0.1482% | 10.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00172 | -84.5% | 0.1456% | 9.8% | yes |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00128 | 112.4% | 0.1435% | 9.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00131 | 108.0% | -0.1419% | -9.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00205 | 68.6% | 0.1405% | 9.5% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | 0.00234 | 59.9% | 0.1402% | 9.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00092 | 151.2% | -0.1386% | -9.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.29

- Top 1% of name-days: 11% of the gross P&L (22% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe -0.22 (return a year -0.52% against -0.70%).
- Against the market: long side -0.97% a year (Sharpe -0.41), short side 0.30% (Sharpe 0.12; positive = its names lagged the market); long share 144%. Raw: long 6.55%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 130% | -0.91% | -0.53 | 0.27 |
| mid | -47% | 0.33% | 0.20 | 0.29 |
| high | 17% | -0.12% | -0.08 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAV@2004-01-02 |  | 0.184% | -26.2% | 659 |
| WSM@2004-01-02 | WSM | 0.179% | -25.5% | 751 |
| BLI@2004-01-02 | BIG | 0.152% | -21.6% | 745 |
| SHLM@2004-01-02 | SHLM | -0.140% | 19.9% | 374 |
| SPLK@2012-04-19 | SPLK | 0.137% | -19.6% | 619 |
| CAMP@2004-01-02 | CAMP | 0.135% | -19.3% | 481 |
| STRP@2013-08-01 | STRP | -0.132% | 18.7% | 108 |
| KMRT@2004-01-02 | SHLD | -0.130% | 18.5% | 440 |
| URBN@2004-01-02 | URBN | -0.120% | 17.2% | 755 |
| PDCO@2004-01-02 | PDCO | -0.118% | 16.8% | 726 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00864 | 151.2% | -1.3070% | 18.6% |  |
| 2021-01-29 | CVM@2004-01-02 | CVM | -0.03004 | 28.6% | -0.8593% | 12.3% |  |
| 2017-07-20 | SHLM@2004-01-02 | SHLM | 0.04077 | -16.7% | -0.6816% | 9.7% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | 0.02590 | 24.8% | 0.6427% | -9.2% |  |
| 2012-10-03 | HPQ@2004-01-02 | HPQ | -0.04353 | -13.0% | 0.5642% | -8.0% |  |
| 2020-06-30 | CTRN@2005-05-18 | CTRN | 0.01919 | 27.1% | 0.5198% | -7.4% |  |
| 2019-01-22 | REVG@2017-01-27 | REVG | -0.05384 | -9.6% | 0.5142% | -7.3% |  |
| 2018-01-05 | FRAN@2011-07-22 | FRAN | -0.02374 | -20.7% | 0.4907% | -7.0% |  |
| 2017-10-19 | ADBE@2004-01-02 | ADBE | 0.03906 | 12.2% | 0.4781% | -6.8% |  |
| 2019-12-27 | MIK@2014-06-27 | MIK | -0.01374 | 32.9% | -0.4520% | 6.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | 0.07 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **78,801**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
