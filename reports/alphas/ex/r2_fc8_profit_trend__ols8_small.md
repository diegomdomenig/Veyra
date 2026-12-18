# r2_fc8_profit_trend__ols8_small

The plain slope (__ols8) in the less liquid half (63-session dollar volume, previous session) only.

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.53 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.59 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 35% / 17% / 55% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 2.67 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.86 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 1.06% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.34% / -0.69% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.28 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | 0.30 | 0.09 |
| residual Sharpe after momentum and reversal | 0.53 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.23 |
| rank IC x 100 | 0.14 | 0.16 |
| IC t-stat | 2.67 | 2.81 |
| P&L t-stat, gross, unsmoothed | 0.86 | 0.27 |
| Sharpe, gross, best-net half-life | 0.60 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.60 | **0.53** | 0.11 | 0.01 | 0.04 |
| unsmoothed (h0) | 0.30 | 0.18 | 0.16 | 0.01 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.04 | 0.03 | -0.03 | 0.02 | -0.03 | 0.18 | -0.02 | 0.09 | 0.01 | -0.04 | -0.06 | -0.03 | -0.05 | 0.14 | 0.05 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 0.30 | -0.13% | 0.63% | 5.0% |
| 2 | -0.03 | 0.24 | -0.08% | 0.52% | 4.1% |
| 5 | 0.07 | 0.33 | 0.20% | 0.46% | 3.6% |
| 10 | 0.19 | 0.43 | 0.51% | 0.42% | 3.3% |
| 20 | 0.31 | 0.54 | 0.84% | 0.39% | 3.1% |
| 40 | 0.36 | 0.58 | 0.98% | 0.36% | 2.9% |
| 60 | 0.39 | 0.60 | 1.06% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.15 | 0.15 | 0.13 | 0.13 | 0.14 | 0.16 | 0.16 | 0.15 | 0.16 | 0.16 | 0.16 | 0.17 | 0.17 | 0.16 | 0.15 | 0.17 | 0.16 | 0.15 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 1.21 | 1.04 | 1.49 | 1.18 | 1.21 | 1.04 |
| 2013 | 0.30 | 0.96 | 0.69 | 1.31 | 0.84 | 0.96 | 0.69 |
| 2014 | 0.37 | 3.14 | 2.85 | 2.04 | 1.57 | 3.14 | 2.85 |
| 2015 | 0.24 | 0.38 | 0.11 | -0.12 | -0.51 | 0.38 | 0.11 |
| 2016 | 0.07 | -0.26 | -0.47 | -0.72 | -1.04 | -0.26 | -0.47 |
| 2017 | 0.22 | -0.06 | -0.30 | 0.22 | -0.15 | -0.06 | -0.30 |
| 2018 | 0.19 | 1.19 | 0.96 | 0.52 | 0.17 | 1.19 | 0.96 |
| 2019 | 0.02 | 0.53 | 0.26 | -0.32 | -0.71 | 0.53 | 0.26 |
| 2020 | -0.32 | -1.58 | -1.82 | -1.98 | -2.29 | -1.58 | -1.82 |
| 2021 | 0.25 | 1.46 | 1.21 | 1.24 | 0.92 | 1.46 | 1.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.60

- Top 1% of name-days: 35% of the gross P&L (17% of the absolute contributions); top 10 names: 55%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.59% against 1.66%).
- Against the market: long side 2.34% a year (Sharpe 0.87), short side -0.69% (Sharpe -0.26; positive = its names lagged the market); long share 141%. Raw: long 9.71%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.15% | 0.07 | 0.62 |
| mid | 81% | 1.34% | 0.77 | 0.36 |
| high | 10% | 0.17% | 0.96 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BECN@2004-09-23 | BECN | 0.265% | 16.0% | 2489 |
| PWN@2004-01-02 |  | 0.175% | 10.6% | 1168 |
| HSNI@2008-08-21 |  | 0.169% | 10.2% | 1494 |
| LOGI@2004-01-02 | LOGI | 0.150% | 9.1% | 2413 |
| POOL@2004-01-02 | POOL | -0.140% | -8.5% | 2489 |
| BKS@2004-01-02 | BKS | -0.139% | -8.4% | 1625 |
| GPAC@2015-10-29 | PRPL | 0.117% | 7.1% | 441 |
| RUBI@2014-04-02 | MGNI | 0.112% | 6.8% | 794 |
| OMER@2009-10-08 | OMER | 0.102% | 6.1% | 1460 |
| ENS@2004-07-30 | ENS | 0.097% | 5.9% | 2415 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-18 | UNA@2004-01-02 | IN | 0.04289 | -27.6% | -1.1817% | -7.1% |  |
| 2012-05-29 | BECN@2004-09-23 | BECN | 0.16421 | 7.2% | 1.1787% | 7.1% |  |
| 2012-04-23 | BKS@2004-01-02 | BKS | -0.06452 | 18.3% | -1.1778% | -7.1% |  |
| 2012-07-26 | PWN@2004-01-02 | CSH | -0.06119 | -18.7% | 1.1433% | 6.9% |  |
| 2012-02-16 | PWN@2004-01-02 | CSH | 0.32126 | 3.3% | 1.0502% | 6.3% |  |
| 2012-07-26 | GTI@2004-01-02 | GTI | -0.05066 | 17.8% | -0.9019% | -5.5% |  |
| 2012-07-19 | POOL@2004-01-02 | POOL | -0.09926 | -9.0% | 0.8941% | 5.4% |  |
| 2012-03-13 | BECN@2004-09-23 | BECN | 0.20910 | 4.1% | 0.8566% | 5.2% |  |
| 2012-03-26 | POOL@2004-01-02 | POOL | -0.22779 | 3.7% | -0.8423% | -5.1% |  |
| 2012-02-16 | EZPW@2004-01-02 | EZPW | -0.31882 | 2.6% | -0.8293% | -5.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: 52% of the gross P&L (13% of the absolute contributions); top 10 names: 68%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.71% against 0.73%).
- Against the market: long side 1.75% a year (Sharpe 0.69), short side -1.02% (Sharpe -0.41; positive = its names lagged the market); long share 239%. Raw: long 9.02%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -90% | -0.66% | -0.34 | 0.63 |
| mid | 190% | 1.39% | 0.88 | 0.34 |
| high | 0% | 0.00% | n/a | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LOGI@2004-01-02 | LOGI | 0.132% | 18.1% | 2053 |
| UNA@2004-01-02 |  | 0.117% | 16.0% | 358 |
| ENS@2004-07-30 | ENS | 0.108% | 14.7% | 2129 |
| PWN@2004-01-02 |  | 0.107% | 14.6% | 1115 |
| GPAC@2015-10-29 | PRPL | 0.105% | 14.3% | 378 |
| LE@2014-04-07 | LE | 0.103% | 14.1% | 1653 |
| CMTL@2004-01-02 | CMTL | -0.092% | -12.5% | 2436 |
| BECN@2004-09-23 | BECN | -0.083% | -11.3% | 1923 |
| VICR@2004-01-02 | VICR | -0.077% | -10.5% | 860 |
| VSTO@2015-02-10 | VSTO | 0.077% | 10.5% | 1172 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.02240 | 51.7% | 1.1577% | 15.8% |  |
| 2012-07-26 | GTI@2004-01-02 | GTI | -0.05755 | 17.8% | -1.0246% | -14.0% |  |
| 2012-05-17 | BECN@2004-09-23 | BECN | 0.17957 | -4.6% | -0.8300% | -11.3% |  |
| 2012-05-29 | BECN@2004-09-23 | BECN | 0.11521 | 7.2% | 0.8270% | 11.3% |  |
| 2012-05-17 | POOL@2004-01-02 | POOL | -0.17957 | -4.5% | 0.8042% | 11.0% |  |
| 2012-05-10 | POOL@2004-01-02 | POOL | -0.24939 | 2.8% | -0.6914% | -9.4% |  |
| 2012-05-30 | ENS@2004-07-30 | ENS | 0.10786 | 6.1% | 0.6580% | 9.0% |  |
| 2012-05-29 | UNA@2004-01-02 | IN | 0.08090 | 8.1% | 0.6560% | 9.0% |  |
| 2012-05-10 | BECN@2004-09-23 | BECN | 0.24939 | -2.5% | -0.6165% | -8.4% |  |
| 2012-07-19 | POOL@2004-01-02 | POOL | -0.06727 | -9.0% | 0.6060% | 8.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.31 | -1.65 |

## Trials

Trials in this window, every evaluation counted: **49,058**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
