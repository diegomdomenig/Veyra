# r2_fs88_line_item_withdrawal__is_h252

Income-statement withdrawals (cogs, gross profit, op income, R&D, SG&A) of the last 252 sessions (10-Ks against two 10-Ks, for the look-back cap).

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.59 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.61 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -245% / 39% / -60% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.48 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.96% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.13% / 1.63% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.51 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.30 | 0.26 |
| residual Sharpe after momentum and reversal | 0.59 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.55 |
| rank IC x 100 | 0.08 | -0.17 |
| IC t-stat | 0.48 | -1.23 |
| P&L t-stat, gross, unsmoothed | 0.92 | 0.80 |
| Sharpe, gross, best-net half-life | 0.55 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.55 | **0.59** | 0.01 | -0.04 | 0.00 |
| unsmoothed (h0) | 0.30 | 0.39 | -0.01 | -0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.02 | -0.03 | 0.02 | -0.02 | -0.03 | -0.01 | 0.05 | 0.04 | 0.03 | -0.04 | -0.06 | 0.02 | -0.09 | -0.01 | 0.02 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 0.30 | 0.23% | 0.40% | 3.2% |
| 2 | 0.13 | 0.33 | 0.37% | 0.34% | 2.7% |
| 5 | 0.17 | 0.37 | 0.48% | 0.33% | 2.6% |
| 10 | 0.20 | 0.39 | 0.56% | 0.32% | 2.5% |
| 20 | 0.27 | 0.46 | 0.75% | 0.31% | 2.4% |
| 40 | 0.34 | 0.54 | 0.94% | 0.30% | 2.4% |
| 60 | 0.36 | 0.55 | 0.96% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.09 | 0.09 | 0.09 | 0.09 | 0.10 | 0.11 | 0.10 | 0.11 | 0.12 | 0.11 | 0.13 | 0.14 | 0.15 | 0.13 | 0.13 | 0.16 | 0.15 | 0.15 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.94 | 0.20 | 0.06 | 0.47 | 0.32 | 0.20 | 0.06 |
| 2013 | 0.24 | -0.39 | -0.61 | -0.25 | -0.53 | -0.39 | -0.61 |
| 2014 | 1.03 | -1.72 | -1.93 | -2.15 | -2.41 | -1.72 | -1.93 |
| 2015 | -0.19 | 0.97 | 0.76 | 0.58 | 0.34 | 0.97 | 0.76 |
| 2016 | -0.71 | 0.11 | -0.11 | 0.34 | 0.08 | 0.11 | -0.11 |
| 2017 | 0.64 | 1.65 | 1.48 | 1.94 | 1.74 | 1.65 | 1.48 |
| 2018 | 0.23 | 2.72 | 2.53 | 1.59 | 1.35 | 2.72 | 2.53 |
| 2019 | -0.03 | -0.64 | -0.84 | -1.06 | -1.31 | -0.64 | -0.84 |
| 2020 | 0.56 | 1.50 | 1.30 | 0.82 | 0.63 | 1.50 | 1.30 |
| 2021 | -0.64 | -0.27 | -0.49 | -0.49 | -0.74 | -0.27 | -0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.55

- Top 1% of name-days: -245% of the gross P&L (39% of the absolute contributions); top 10 names: -60%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.54% against 1.49%).
- Against the market: long side -0.13% a year (Sharpe -0.10), short side 1.63% (Sharpe 0.58; positive = its names lagged the market); long share -8%. Raw: long 7.25%, short -5.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.85% | 0.48 | 0.25 |
| mid | 5% | 0.07% | 0.04 | 0.31 |
| high | 38% | 0.57% | 0.35 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| YHOO@2004-01-02 | AABA | -0.322% | -21.6% | 1273 |
| APPY@2007-08-28 | RIOT | 0.274% | 18.4% | 439 |
| AVN@2004-01-02 |  | -0.227% | -15.3% | 189 |
| ZGNX@2010-11-23 | ZGNX | -0.224% | -15.1% | 1574 |
| FMI@2013-09-25 |  | -0.215% | -14.5% | 862 |
| GOOG@2004-08-19 | GOOG | -0.195% | -13.1% | 829 |
| ITT@2004-01-02 | ITT | -0.186% | -12.5% | 2363 |
| OCN@2004-01-02 | OCN | 0.182% | 12.2% | 971 |
| AKS@2004-01-02 | AKS | 0.176% | 11.8% | 727 |
| WMS@2014-07-25 | WMS | -0.155% | -10.4% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.01504 | 85.3% | -1.2835% | -8.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00625 | 172.2% | -1.0758% | -7.2% |  |
| 2018-01-22 | VR@2007-07-25 | VR | -0.02088 | 44.0% | -0.9193% | -6.2% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.01357 | 54.5% | -0.7393% | -5.0% |  |
| 2017-04-20 | OCN@2004-01-02 | OCN | -0.01358 | -53.9% | 0.7321% | 4.9% |  |
| 2017-09-19 | SNCR@2006-06-15 | SNCR | -0.01751 | -41.4% | 0.7245% | 4.9% |  |
| 2018-02-16 | APPY@2007-08-28 | RIOT | -0.02101 | -33.4% | 0.7011% | 4.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00695 | 98.0% | -0.6805% | -4.6% |  |
| 2012-11-13 | AKS@2004-01-02 | AKS | -0.03734 | -17.6% | 0.6565% | 4.4% |  |
| 2019-08-14 | MYGN@2004-01-02 | MYGN | -0.01464 | -42.8% | 0.6259% | 4.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: -550% of the gross P&L (42% of the absolute contributions); top 10 names: -108%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.95% against 0.87%).
- Against the market: long side -0.11% a year (Sharpe -0.08), short side 1.01% (Sharpe 0.34; positive = its names lagged the market); long share -12%. Raw: long 7.26%, short -6.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 92% | 0.80% | 0.44 | 0.25 |
| mid | -4% | -0.03% | -0.02 | 0.31 |
| high | 12% | 0.10% | 0.06 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| YHOO@2004-01-02 | AABA | -0.296% | -33.9% | 1273 |
| FMI@2013-09-25 |  | -0.290% | -33.2% | 862 |
| APPY@2007-08-28 | RIOT | 0.225% | 25.8% | 439 |
| SGMS@2004-01-02 | SGMS | -0.202% | -23.1% | 2363 |
| AVN@2004-01-02 |  | -0.201% | -23.1% | 189 |
| WFR@2004-01-02 | SUNE | 0.193% | 22.2% | 671 |
| PLCE@2004-01-02 | PLCE | -0.192% | -22.0% | 2363 |
| CRR@2004-01-02 | CRR | -0.183% | -21.0% | 1567 |
| AKS@2004-01-02 | AKS | 0.176% | 20.2% | 727 |
| GOOG@2004-08-19 | GOOG | -0.170% | -19.5% | 829 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.01329 | 85.3% | -1.1340% | -13.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00952 | 98.0% | -0.9325% | -10.7% |  |
| 2017-04-27 | SNCR@2006-06-15 | SNCR | -0.02017 | -46.0% | 0.9284% | 10.7% |  |
| 2018-01-22 | VR@2007-07-25 | VR | -0.01947 | 44.0% | -0.8573% | -9.8% |  |
| 2017-09-19 | SNCR@2006-06-15 | SNCR | -0.02058 | -41.4% | 0.8513% | 9.8% |  |
| 2017-06-23 | SNCR@2006-06-15 | SNCR | -0.02395 | 33.3% | -0.7985% | -9.2% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.01415 | 54.5% | -0.7707% | -8.8% |  |
| 2017-11-07 | KIND@2004-01-02 | KND | -0.01861 | 40.0% | -0.7443% | -8.5% |  |
| 2017-05-25 | BCRX@2004-01-02 | BCRX | -0.02244 | 31.2% | -0.6998% | -8.0% |  |
| 2017-10-06 | SNCR@2006-06-15 | SNCR | -0.02131 | 32.0% | -0.6820% | -7.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.15 | -0.26 |

## Trials

Trials in this window, every evaluation counted: **49,184**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
