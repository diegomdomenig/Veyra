# r2_fc8_profit_trend__xctrl

The main slope minus its cross-sectional fit on the ranks of FC6's 12-quarter EPS track record (state), ROA (net_income_ttm / assets) and the latest year-on-year change (__ctrl_yoy): the trend beyond the steady-grower trait, the level and the news.

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.53** |
| Sharpe, gross, unsmoothed | -0.84 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.42 / -0.76 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.57 / -0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -37% / 13% / -24% |
| rank IC (1 session ahead), mean | -0.0047 |
| IC information ratio, annualised | -1.69 |
| IC t-stat (Newey-West, 10 lags) | -5.01 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0047 / -5.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.84 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.84 |
| Sharpe, net, traded one session later | -0.82 |
| Sharpe, net of the cost model ($100M) | -1.14 |
| annual return, net of 5 bps | -1.57% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.41% / -1.37% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 54% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.53 | -0.40 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.84 | -0.74 |
| residual Sharpe after momentum and reversal | -0.42 | -0.46 |
| Sharpe, gross, returns clipped at ±30% | -0.57 | -0.44 |
| rank IC x 100 | -0.47 | -0.52 |
| IC t-stat | -5.01 | -4.41 |
| P&L t-stat, gross, unsmoothed | -2.56 | -2.18 |
| Sharpe, gross, best-net half-life | -0.53 | -0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.84 | -0.64 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.53 | **-0.42** | -0.17 | 0.01 | 0.17 |
| unsmoothed (h0) | -0.84 | -0.76 | -0.14 | 0.00 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.12 | -0.09 | -0.01 | 0.01 | 0.05 | -0.36 | 0.01 | -0.16 | -0.11 | 0.18 | 0.19 | 0.08 | 0.13 | -0.16 | 0.17 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.36 | -0.84 | -2.33% | 0.65% | 5.2% |
| 2 | -1.32 | -0.86 | -2.27% | 0.53% | 4.2% |
| 5 | -1.21 | -0.80 | -2.11% | 0.47% | 3.7% |
| 10 | -1.06 | -0.68 | -1.86% | 0.42% | 3.3% |
| 20 | -0.93 | -0.58 | -1.67% | 0.38% | 3.0% |
| 40 | -0.88 | -0.56 | -1.62% | 0.35% | 2.8% |
| 60 | -0.84 | -0.53 | -1.57% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.47 | -0.46 | -0.47 | -0.45 | -0.46 | -0.47 | -0.42 | -0.42 | -0.42 | -0.40 | -0.41 | -0.40 | -0.37 | -0.34 | -0.32 | -0.31 | -0.30 | -0.27 | -0.28 | -0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.49 | -2.28 | -2.62 | -2.53 | -3.05 | -2.28 | -2.62 |
| 2013 | -0.23 | -1.71 | -2.14 | -1.69 | -2.33 | -1.71 | -2.14 |
| 2014 | 0.53 | 0.10 | -0.22 | 0.92 | 0.29 | 0.10 | -0.22 |
| 2015 | -0.77 | -1.11 | -1.45 | -1.44 | -2.07 | -1.11 | -1.45 |
| 2016 | 0.21 | 0.51 | 0.21 | 0.87 | 0.30 | 0.51 | 0.21 |
| 2017 | -1.23 | -1.58 | -1.90 | -2.49 | -3.02 | -1.58 | -1.90 |
| 2018 | -0.35 | 0.71 | 0.33 | 0.29 | -0.35 | 0.71 | 0.33 |
| 2019 | -0.10 | 0.81 | 0.45 | -0.52 | -1.04 | 0.81 | 0.45 |
| 2020 | -0.63 | -0.72 | -0.95 | -0.85 | -1.21 | -0.72 | -0.95 |
| 2021 | -0.67 | -0.18 | -0.48 | -0.85 | -1.36 | -0.18 | -0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.53

- Top 1% of name-days: -37% of the gross P&L (13% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe -0.57 (return a year -1.03% against -0.98%).
- Against the market: long side 0.41% a year (Sharpe 0.27), short side -1.37% (Sharpe -0.73; positive = its names lagged the market); long share -43%. Raw: long 8.27%, short -9.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | -0.37% | -0.36 | 0.31 |
| mid | 1% | -0.01% | -0.01 | 0.32 |
| high | 62% | -0.60% | -0.61 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.171% | -17.4% | 2285 |
| FLGT@2016-09-29 | FLGT | 0.077% | -7.9% | 442 |
| MU@2004-01-02 | MU | -0.064% | 6.6% | 2308 |
| RUBI@2014-04-02 | MGNI | 0.056% | -5.7% | 795 |
| CORT@2004-04-14 | CORT | -0.051% | 5.2% | 1177 |
| NVCR@2015-10-02 | NVCR | 0.048% | -4.9% | 1051 |
| AVN@2004-01-02 |  | 0.048% | -4.9% | 189 |
| STAA@2004-01-02 | STAA | -0.047% | 4.8% | 861 |
| STRP@2013-08-01 |  | -0.047% | 4.8% | 565 |
| GPAC@2015-10-29 | PRPL | 0.046% | -4.7% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00302 | 134.8% | 0.4072% | -4.2% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | -0.00680 | 51.7% | -0.3514% | 3.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00294 | 103.9% | 0.3053% | -3.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00187 | 151.2% | -0.2829% | 2.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00304 | 92.7% | 0.2817% | -2.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00214 | 130.0% | 0.2782% | -2.8% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00301 | 85.3% | 0.2568% | -2.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00148 | 172.2% | -0.2547% | 2.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00141 | 170.8% | -0.2411% | 2.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00301 | 67.9% | 0.2043% | -2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.84

- Top 1% of name-days: -27% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe -0.88 (return a year -1.46% against -1.43%).
- Against the market: long side 0.24% a year (Sharpe 0.16), short side -1.65% (Sharpe -0.96; positive = its names lagged the market); long share -17%. Raw: long 8.10%, short -9.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | -0.47% | -0.52 | 0.30 |
| mid | 17% | -0.24% | -0.27 | 0.32 |
| high | 50% | -0.71% | -0.78 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.122% | -8.6% | 2285 |
| FLGT@2016-09-29 | FLGT | 0.060% | -4.2% | 442 |
| KMRT@2004-01-02 | SHLD | -0.056% | 3.9% | 1490 |
| WTW@2004-01-02 | WW | -0.053% | 3.7% | 2257 |
| STMP@2004-01-02 |  | -0.051% | 3.6% | 2072 |
| TEX@2004-01-02 | TEX | -0.050% | 3.5% | 2517 |
| HPQ@2004-01-02 | HPQ | -0.049% | 3.5% | 2517 |
| RCII@2004-01-02 | RCII | -0.048% | 3.4% | 2228 |
| MU@2004-01-02 | MU | -0.047% | 3.3% | 2308 |
| RUBI@2014-04-02 | MGNI | 0.046% | -3.2% | 795 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00231 | 134.8% | 0.3109% | -2.2% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | -0.00503 | 51.7% | -0.2599% | 1.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00139 | 172.2% | -0.2391% | 1.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00221 | 103.9% | 0.2302% | -1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00126 | 170.8% | -0.2158% | 1.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00232 | 92.7% | 0.2153% | -1.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00157 | 130.0% | 0.2043% | -1.4% |  |
| 2012-05-21 | CBE@2004-01-02 | CBE | -0.00758 | 25.1% | -0.1906% | 1.3% |  |
| 2012-05-16 | JCP@2004-01-02 | JCP | 0.00874 | -19.7% | -0.1724% | 1.2% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | 0.00916 | 18.8% | 0.1720% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | -0.42 | -0.62 |

## Trials

Trials in this window, every evaluation counted: **49,758**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
