# r2_fs78_opinc_reclass_shift__nomask

As the main score without the adoption mask (keeps the mechanical ASU 2017-07 pension-cost recasts).

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.57 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.61 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 5% / 36% / 5% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.69 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 1.02% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.86% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.62 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.32 | 0.30 |
| residual Sharpe after momentum and reversal | 0.57 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.63 |
| rank IC x 100 | 0.11 | 0.17 |
| IC t-stat | 0.69 | 1.14 |
| P&L t-stat, gross, unsmoothed | 1.07 | 0.97 |
| Sharpe, gross, best-net half-life | 0.60 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.44 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.60 | **0.57** | 0.04 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.32 | 0.30 | 0.03 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | 0.10 | -0.07 | -0.02 | 0.06 | 0.09 | 0.02 | 0.08 | -0.02 | -0.03 | -0.04 | -0.03 | -0.06 | 0.06 | 0.03 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 0.32 | 0.28% | 0.46% | 3.7% |
| 2 | 0.15 | 0.36 | 0.46% | 0.39% | 3.1% |
| 5 | 0.17 | 0.38 | 0.53% | 0.37% | 2.9% |
| 10 | 0.23 | 0.43 | 0.69% | 0.35% | 2.8% |
| 20 | 0.29 | 0.49 | 0.85% | 0.34% | 2.7% |
| 40 | 0.37 | 0.57 | 1.02% | 0.32% | 2.5% |
| 60 | 0.39 | 0.60 | 1.02% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.12 | 0.10 | 0.08 | 0.08 | 0.07 | 0.04 | 0.05 | 0.07 | 0.08 | 0.05 | 0.05 | 0.02 | 0.03 | 0.01 | 0.02 | 0.03 | 0.04 | 0.01 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.36 | 0.15 | 0.37 | 0.12 | 0.36 | 0.15 |
| 2013 | 0.42 | -0.15 | -0.39 | -0.41 | -0.71 | -0.15 | -0.39 |
| 2014 | -0.12 | 1.41 | 1.21 | 1.56 | 1.30 | 1.41 | 1.21 |
| 2015 | 0.72 | 0.81 | 0.60 | 0.47 | 0.23 | 0.81 | 0.60 |
| 2016 | 0.22 | 0.77 | 0.58 | 0.16 | -0.06 | 0.77 | 0.58 |
| 2017 | -0.37 | 2.21 | 2.02 | 2.79 | 2.56 | 2.21 | 2.02 |
| 2018 | -0.72 | 0.17 | -0.08 | -0.37 | -0.75 | 0.17 | -0.08 |
| 2019 | -0.25 | -0.16 | -0.47 | -0.16 | -0.52 | -0.16 | -0.47 |
| 2020 | -0.07 | 1.41 | 1.17 | 0.11 | -0.14 | 1.41 | 1.17 |
| 2021 | 1.09 | -1.02 | -1.20 | -0.81 | -0.96 | -1.02 | -1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.60

- Top 1% of name-days: 5% of the gross P&L (36% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.55% against 1.57%).
- Against the market: long side 0.72% a year (Sharpe 0.35), short side 0.86% (Sharpe 0.35; positive = its names lagged the market); long share 46%. Raw: long 8.58%, short -7.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.19% | 0.11 | 0.31 |
| mid | 33% | 0.53% | 0.30 | 0.34 |
| high | 54% | 0.86% | 0.55 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | 0.217% | 13.8% | 2517 |
| BLNK@2018-02-14 | BLNK | 0.198% | 12.6% | 336 |
| TLRY@2018-07-19 | TLRY | -0.194% | -12.3% | 588 |
| BCEI@2011-12-15 |  | -0.186% | -11.8% | 1379 |
| PANL@2004-01-02 | OLED | 0.181% | 11.5% | 2461 |
| ENDP@2004-01-02 | ENDP | 0.171% | 10.9% | 1927 |
| AXK@2004-01-02 | AXDX | -0.168% | -10.7% | 1302 |
| CLF@2004-01-02 | CLF | 0.161% | 10.2% | 2223 |
| DAR@2004-01-02 | DAR | -0.148% | -9.4% | 2517 |
| MU@2004-01-02 | MU | -0.147% | -9.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.02654 | 38.3% | -1.0167% | -6.5% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.01268 | 74.6% | -0.9456% | -6.0% |  |
| 2012-12-11 | TNS@2004-03-16 | TNS | -0.01613 | 42.6% | -0.6870% | -4.4% |  |
| 2013-05-29 | STEI@2004-01-02 | STEI | -0.01898 | 33.2% | -0.6293% | -4.0% |  |
| 2012-02-28 | CECO@2004-01-02 | CECO | -0.03035 | -18.8% | 0.5690% | 3.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00311 | 172.2% | -0.5348% | -3.4% |  |
| 2021-08-06 | SWCH@2017-10-06 | SWCH | -0.02566 | 19.7% | -0.5067% | -3.2% |  |
| 2012-08-01 | CECO@2004-01-02 | CECO | -0.02288 | -21.7% | 0.4954% | 3.2% |  |
| 2021-07-28 | TLRY@2018-07-19 | TLRY | 0.01918 | 25.8% | 0.4942% | 3.1% |  |
| 2017-05-18 | LJPC@2004-01-02 | LJPC | 0.02010 | 23.9% | 0.4798% | 3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: -10% of the gross P&L (43% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 1.01% against 0.99%).
- Against the market: long side 0.30% a year (Sharpe 0.12), short side 0.70% (Sharpe 0.26; positive = its names lagged the market); long share 30%. Raw: long 8.16%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 0.72% | 0.34 | 0.31 |
| mid | 2% | 0.02% | 0.01 | 0.34 |
| high | 26% | 0.25% | 0.14 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.364% | -36.6% | 588 |
| NBR@2004-01-02 | NBR | 0.348% | 35.1% | 2037 |
| DAR@2004-01-02 | DAR | -0.235% | -23.6% | 2517 |
| EB@2018-09-20 | EB | 0.228% | 23.0% | 568 |
| MU@2004-01-02 | MU | -0.213% | -21.4% | 2517 |
| COH@2004-01-02 | TPR | -0.196% | -19.7% | 2517 |
| SGMS@2004-01-02 | SGMS | 0.194% | 19.6% | 2517 |
| PANL@2004-01-02 | OLED | 0.188% | 19.0% | 2461 |
| DGI@2009-05-14 |  | 0.188% | 18.9% | 1428 |
| DVN@2004-01-02 | DVN | -0.172% | -17.4% | 1247 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.01355 | 74.6% | -1.0106% | -10.2% |  |
| 2021-09-09 | GEVO@2011-02-09 | GEVO | 0.02718 | 37.1% | 1.0094% | 10.2% |  |
| 2021-04-08 | PTC@2004-01-02 | PAR | 0.03835 | 25.5% | 0.9779% | 9.9% |  |
| 2012-12-11 | TNS@2004-03-16 | TNS | -0.02087 | 42.6% | -0.8889% | -9.0% |  |
| 2021-11-08 | CRON@2018-02-27 | CRON | -0.03310 | 25.7% | -0.8492% | -8.6% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.02085 | 38.3% | -0.7986% | -8.1% |  |
| 2021-07-28 | TLRY@2018-07-19 | TLRY | 0.03016 | 25.8% | 0.7771% | 7.8% |  |
| 2016-02-25 | RATE@2011-06-17 | RATE | -0.01693 | -42.6% | 0.7211% | 7.3% |  |
| 2021-03-11 | TLRY@2018-07-19 | TLRY | 0.04173 | 17.0% | 0.7090% | 7.2% |  |
| 2020-12-10 | EGHT@2004-01-02 | EGHT | -0.01930 | 34.7% | -0.6695% | -6.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.05 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **39,118**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
