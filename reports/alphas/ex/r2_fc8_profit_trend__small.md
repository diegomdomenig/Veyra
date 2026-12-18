# r2_fc8_profit_trend__small

The main slope in the less liquid half (63-session dollar volume, previous session) only; the catalogue predicts it is stronger there.

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.67 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.72 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 17% / 80% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 2.73 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 1.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.42 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.56 |
| Sharpe, net, traded one session later | 0.54 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 2.14% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.82% / -0.08% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.25 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | 0.48 | 0.24 |
| residual Sharpe after momentum and reversal | 0.67 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.18 |
| rank IC x 100 | 0.14 | 0.13 |
| IC t-stat | 2.73 | 2.36 |
| P&L t-stat, gross, unsmoothed | 1.42 | 0.76 |
| Sharpe, gross, best-net half-life | 0.71 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.11 |
| best-net half-life | 60 | 5 |
| style R² | 0.03 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.71 | **0.67** | 0.12 | -0.01 | 0.02 |
| unsmoothed (h0) | 0.48 | 0.39 | 0.17 | -0.01 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.05 | 0.02 | -0.03 | 0.02 | -0.03 | 0.14 | 0.02 | 0.04 | 0.02 | -0.02 | -0.03 | -0.03 | -0.02 | 0.10 | 0.03 | 0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 0.48 | 0.40% | 0.58% | 4.6% |
| 2 | 0.42 | 0.63 | 1.44% | 0.48% | 3.8% |
| 5 | 0.41 | 0.59 | 1.50% | 0.43% | 3.4% |
| 10 | 0.43 | 0.60 | 1.63% | 0.40% | 3.2% |
| 20 | 0.47 | 0.63 | 1.81% | 0.37% | 3.0% |
| 40 | 0.52 | 0.68 | 2.01% | 0.35% | 2.8% |
| 60 | 0.56 | 0.71 | 2.14% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.13 | 0.13 | 0.12 | 0.13 | 0.13 | 0.13 | 0.11 | 0.12 | 0.12 | 0.13 | 0.13 | 0.15 | 0.14 | 0.14 | 0.12 | 0.13 | 0.13 | 0.12 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 1.66 | 1.57 | 1.56 | 1.32 | 1.66 | 1.57 |
| 2013 | 0.26 | 0.92 | 0.65 | 1.08 | 0.66 | 0.92 | 0.65 |
| 2014 | 0.46 | 3.28 | 2.99 | 3.14 | 2.71 | 3.28 | 2.99 |
| 2015 | 0.31 | 0.18 | -0.10 | 0.03 | -0.34 | 0.18 | -0.10 |
| 2016 | 0.04 | -0.10 | -0.32 | -0.68 | -0.96 | -0.10 | -0.32 |
| 2017 | 0.27 | 0.11 | -0.13 | 0.69 | 0.33 | 0.11 | -0.13 |
| 2018 | 0.16 | 1.28 | 1.05 | 1.25 | 0.94 | 1.28 | 1.05 |
| 2019 | -0.10 | 0.50 | 0.23 | -0.89 | -1.27 | 0.50 | 0.23 |
| 2020 | -0.25 | -1.47 | -1.71 | -1.98 | -2.29 | -1.47 | -1.71 |
| 2021 | 0.14 | 1.20 | 0.95 | 1.15 | 0.82 | 1.20 | 0.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.71

- Top 1% of name-days: 53% of the gross P&L (17% of the absolute contributions); top 10 names: 80%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 2.34% against 2.73%).
- Against the market: long side 2.82% a year (Sharpe 0.78), short side -0.08% (Sharpe -0.03; positive = its names lagged the market); long share 103%. Raw: long 10.18%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.16% | 0.08 | 0.62 |
| mid | 88% | 2.41% | 0.70 | 0.36 |
| high | 6% | 0.17% | 0.97 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BKS@2004-01-02 | BKS | 0.679% | 24.8% | 1625 |
| EZPW@2004-01-02 | EZPW | 0.553% | 20.2% | 979 |
| HSNI@2008-08-21 |  | 0.182% | 6.7% | 1494 |
| LOGI@2004-01-02 | LOGI | 0.124% | 4.5% | 2413 |
| GPAC@2015-10-29 | PRPL | 0.120% | 4.4% | 441 |
| RUBI@2014-04-02 | MGNI | 0.115% | 4.2% | 794 |
| PWN@2004-01-02 |  | 0.106% | 3.9% | 1168 |
| GTI@2004-01-02 |  | 0.103% | 3.8% | 683 |
| OMER@2009-10-08 | OMER | 0.100% | 3.7% | 1460 |
| LE@2014-04-07 | LE | 0.098% | 3.6% | 1653 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.15365 | 51.7% | 7.9407% | 29.1% |  |
| 2012-04-20 | EZPW@2004-01-02 | EZPW | -0.26880 | -13.6% | 3.6590% | 13.4% |  |
| 2012-07-26 | GTI@2004-01-02 | GTI | -0.06693 | 17.8% | -1.1915% | -4.4% |  |
| 2012-04-18 | UNA@2004-01-02 | IN | 0.03792 | -27.6% | -1.0450% | -3.8% |  |
| 2012-02-16 | PWN@2004-01-02 | CSH | 0.29809 | 3.3% | 0.9745% | 3.6% |  |
| 2012-04-11 | HSNI@2008-08-21 | HSNI | 0.25981 | 3.6% | 0.9346% | 3.4% |  |
| 2012-03-19 | EZPW@2004-01-02 | EZPW | -0.25430 | 3.5% | -0.9006% | -3.3% |  |
| 2012-03-06 | EZPW@2004-01-02 | EZPW | -0.25731 | -3.5% | 0.8896% | 3.3% |  |
| 2012-07-26 | PWN@2004-01-02 | CSH | -0.04688 | -18.7% | 0.8758% | 3.2% |  |
| 2012-05-01 | BKS@2004-01-02 | BKS | 0.14131 | -6.1% | -0.8581% | -3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: 37% of the gross P&L (13% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.06% against 1.22%).
- Against the market: long side 1.98% a year (Sharpe 0.75), short side -0.76% (Sharpe -0.31; positive = its names lagged the market); long share 163%. Raw: long 9.25%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.03% | -0.02 | 0.63 |
| mid | 103% | 1.25% | 0.68 | 0.34 |
| high | 0% | 0.00% | n/a | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BKS@2004-01-02 | BKS | 0.223% | 18.2% | 1252 |
| LOGI@2004-01-02 | LOGI | 0.142% | 11.6% | 2053 |
| AM@2004-01-02 |  | 0.131% | 10.7% | 338 |
| LE@2014-04-07 | LE | 0.120% | 9.9% | 1653 |
| CMTL@2004-01-02 | CMTL | -0.115% | -9.4% | 2436 |
| GPAC@2015-10-29 | PRPL | 0.112% | 9.2% | 378 |
| SSD@2004-01-02 | SSD | -0.109% | -9.0% | 2375 |
| KEM@2010-06-22 |  | 0.089% | 7.3% | 528 |
| LEAP@2005-06-29 |  | 0.086% | 7.1% | 327 |
| VICR@2004-01-02 | VICR | -0.083% | -6.8% | 860 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.06083 | 51.7% | 3.1435% | 25.8% |  |
| 2012-07-26 | GTI@2004-01-02 | GTI | -0.07292 | 17.8% | -1.2982% | -10.6% |  |
| 2012-06-05 | PLT@2004-01-02 | PLT | 0.08550 | 6.9% | 0.5877% | 4.8% |  |
| 2012-06-29 | PLT@2004-01-02 | PLT | 0.08358 | 6.4% | 0.5324% | 4.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00434 | 112.4% | 0.4874% | 4.0% |  |
| 2012-07-26 | PWN@2004-01-02 | CSH | -0.02583 | -18.7% | 0.4825% | 4.0% |  |
| 2012-10-17 | CYMI@2004-01-02 | CYMI | -0.00951 | 49.4% | -0.4694% | -3.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00323 | 130.0% | 0.4194% | 3.4% |  |
| 2012-06-01 | GTI@2004-01-02 | GTI | -0.06616 | -6.2% | 0.4092% | 3.4% |  |
| 2012-05-29 | PWN@2004-01-02 | CSH | -0.14684 | 2.7% | -0.4001% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.27 | -1.65 |

## Trials

Trials in this window, every evaluation counted: **49,380**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
