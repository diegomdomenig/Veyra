# r2_ea71_runup_reversal_into_release__cum

EA71: minus the industry-relative run-up from X - 5 to the close of t-1 over its 63-session std, in W(2) (X: the next fiscal quarter's release date a year earlier + 364 days), regular reporters, JR weight; ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.11** |
| Sharpe, gross, unsmoothed | -0.41 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.18 / -0.51 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.08 / -0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 389% / 17% / 219% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.39 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0058 / -1.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -0.41% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / -0.37% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 40% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.19 |
| best-gross half-life | 40 | 2 |
| Sharpe, gross, unsmoothed | -0.41 | -0.19 |
| residual Sharpe after momentum and reversal | 0.18 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | 0.21 |
| rank IC x 100 | 0.03 | 0.08 |
| IC t-stat | 0.39 | 0.87 |
| P&L t-stat, gross, unsmoothed | -1.19 | -0.55 |
| Sharpe, gross, best-net half-life | 0.10 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.11 | **0.18** | -0.16 | 0.06 | 0.21 |
| unsmoothed (h0) | -0.41 | -0.51 | -0.05 | 0.31 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.18 | -0.02 | -0.09 | 0.04 | 0.08 | -0.42 | -0.09 | -0.21 | -0.17 | 0.24 | 0.22 | 0.12 | 0.14 | -0.18 | 0.25 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.03 | -0.41 | -8.92% | 5.28% | 41.9% |
| 2 | -0.48 | 0.10 | -2.00% | 2.31% | 18.3% |
| 5 | -0.61 | 0.05 | -1.61% | 1.61% | 12.7% |
| 10 | -0.71 | -0.08 | -1.66% | 1.29% | 10.2% |
| 20 | -0.33 | 0.09 | -0.60% | 0.57% | 4.6% |
| 40 | -0.26 | 0.11 | -0.44% | 0.43% | 3.4% |
| 60 | -0.24 | 0.10 | -0.41% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.08 | 0.05 | 0.02 | 0.16 | 0.08 | 0.06 | 0.01 | 0.11 | 0.09 | -0.01 | 0.01 | 0.03 | -0.12 | -0.10 | -0.13 | -0.12 | 0.02 | 0.08 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 0.01 | 1.29 | 0.78 | -1.26 | -2.15 | 1.44 | 0.93 |
| 2015 | -0.06 | -1.13 | -1.61 | -0.77 | -1.65 | -0.98 | -1.43 |
| 2016 | 0.13 | 1.58 | 1.12 | -0.36 | -1.10 | 1.67 | 1.24 |
| 2017 | 0.28 | -0.95 | -1.33 | -0.88 | -1.64 | -1.14 | -1.50 |
| 2018 | 0.16 | 0.02 | -0.45 | 0.83 | -0.03 | 0.00 | -0.43 |
| 2019 | -0.48 | -0.67 | -1.14 | -1.69 | -2.13 | -0.97 | -1.42 |
| 2020 | 0.13 | 0.52 | 0.21 | -0.36 | -1.05 | 0.59 | 0.30 |
| 2021 | 0.07 | 0.12 | -0.23 | 1.25 | 0.38 | 0.09 | -0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.11

- Top 1% of name-days: 389% of the gross P&L (17% of the absolute contributions); top 10 names: 219%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.14% against 0.18%).
- Against the market: long side 0.54% a year (Sharpe 0.44), short side -0.36% (Sharpe -0.29; positive = its names lagged the market); long share 295%. Raw: long 5.98%, short -5.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -202% | -0.37% | -0.36 | 0.26 |
| mid | 118% | 0.22% | 0.22 | 0.26 |
| high | 184% | 0.34% | 0.39 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WLL@2004-01-02 | WLL | 0.095% | 52.0% | 1435 |
| NVAX@2004-01-02 | NVAX | 0.092% | 50.3% | 883 |
| AMD@2004-01-02 | AMD | 0.081% | 44.0% | 1379 |
| FLDM@2011-02-10 | FLDM | -0.062% | -33.9% | 822 |
| CELH@2017-05-24 | CELH | -0.059% | -32.3% | 292 |
| MGNX@2013-10-10 | MGNX | 0.055% | 30.0% | 1428 |
| AKS@2004-01-02 | AKS | 0.054% | 29.5% | 500 |
| SNDK@2004-01-02 |  | 0.051% | 27.8% | 537 |
| KGC@2004-01-02 | KGC | 0.048% | 26.2% | 501 |
| GPRO@2014-06-26 | GPRO | 0.047% | 25.7% | 279 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-05 | GPRO@2014-06-26 | GPRO | -0.02229 | -19.1% | 0.4267% | 23.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00173 | 230.9% | 0.4005% | 21.9% |  |
| 2015-08-06 | RDYN@2006-06-28 | CSII | 0.01770 | -20.9% | -0.3697% | -20.2% |  |
| 2014-04-17 | SNDK@2004-01-02 | SNDK | 0.03836 | 9.4% | 0.3611% | 19.8% |  |
| 2018-11-06 | MBUU@2014-01-31 | MBUU | -0.01982 | 16.5% | -0.3269% | -17.9% |  |
| 2014-04-15 | CLB@2004-01-02 | CLB | -0.12329 | 2.5% | -0.3031% | -16.6% |  |
| 2016-07-25 | AMD@2004-01-02 | AMD | 0.01996 | 14.7% | 0.2940% | 16.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00224 | 130.4% | 0.2925% | 16.0% |  |
| 2015-11-04 | MXL@2010-03-24 | MXL | 0.01020 | 27.9% | 0.2842% | 15.5% |  |
| 2015-11-03 | CZN@2004-01-02 | FTR | 0.04104 | -6.8% | -0.2784% | -15.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.41

- Top 1% of name-days: 129% of the gross P&L (27% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe -0.40 (return a year -3.31% against -3.55%).
- Against the market: long side -2.28% a year (Sharpe -0.36), short side -1.20% (Sharpe -0.19; positive = its names lagged the market); long share 65%. Raw: long 1.49%, short -5.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 122% | -4.32% | -0.73 | 0.13 |
| mid | 12% | -0.43% | -0.10 | 0.12 |
| high | -34% | 1.20% | 0.28 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BGG@2004-01-02 | BGG | -0.665% | 18.7% | 47 |
| ZAGG@2009-11-10 | ZAGG | 0.546% | -15.4% | 36 |
| FRAN@2011-07-22 | FRAN | 0.457% | -12.9% | 4 |
| SMAR@2018-04-27 | SMAR | -0.430% | 12.1% | 12 |
| SONO@2018-08-02 | SONO | -0.360% | 10.2% | 30 |
| PSTG@2015-10-07 | PSTG | -0.345% | 9.7% | 35 |
| CODX@2017-07-12 | CODX | 0.345% | -9.7% | 14 |
| ZGNX@2010-11-23 | ZGNX | 0.344% | -9.7% | 73 |
| STGS@2004-01-02 | SSI | -0.339% | 9.6% | 15 |
| BTAI@2018-03-08 | BTAI | -0.329% | 9.3% | 10 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | -0.09465 | -54.4% | 5.1496% | -14.5% |  |
| 2019-08-15 | BGG@2004-01-02 | BGG | 0.11506 | -44.5% | -5.1198% | 14.4% |  |
| 2016-12-06 | FRAN@2011-07-22 | FRAN | 0.12011 | 28.8% | 3.4548% | -9.7% |  |
| 2016-12-08 | CIEN@2004-01-02 | CIEN | 0.21938 | 15.1% | 3.3212% | -9.4% |  |
| 2019-08-28 | PAHC@2014-04-11 | PAHC | -0.10418 | -31.1% | 3.2440% | -9.2% |  |
| 2019-08-22 | JWN@2004-01-02 | JWN | 0.18652 | 15.9% | 2.9587% | -8.3% |  |
| 2020-08-14 | BTAI@2018-03-08 | BTAI | 0.17638 | -16.1% | -2.8364% | 8.0% |  |
| 2020-05-18 | DE@2004-01-02 | DE | 0.29295 | 9.4% | 2.7642% | -7.8% |  |
| 2016-11-11 | NVDA@2004-01-02 | NVDA | 0.09194 | 29.8% | 2.7404% | -7.7% |  |
| 2017-03-10 | ZGNX@2010-11-23 | ZGNX | 0.20029 | 13.1% | 2.6216% | -7.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | 0.08 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **68,798**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
