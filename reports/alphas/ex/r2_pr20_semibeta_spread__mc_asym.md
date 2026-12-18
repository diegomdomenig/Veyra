# r2_pr20_semibeta_spread__mc_asym

(βN − βP) ⟂ β: falling with the market more than rising with it (mc).

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.05** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.34 / -0.45 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.03 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -15% / 13% / 252% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.61 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.07 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.51% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.07% / 0.05% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | 0.11 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.02 | 0.07 |
| residual Sharpe after momentum and reversal | -0.34 | -0.11 |
| Sharpe, gross, returns clipped at ±30% | -0.03 | 0.03 |
| rank IC x 100 | 0.07 | 0.06 |
| IC t-stat | 0.61 | 0.44 |
| P&L t-stat, gross, unsmoothed | 0.07 | 0.21 |
| Sharpe, gross, best-net half-life | 0.05 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.10 |
| best-net half-life | 10 | 10 |
| style R² | 0.42 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.05 | **-0.34** | 0.23 | 0.12 | 0.27 |
| unsmoothed (h0) | 0.02 | -0.45 | 0.26 | 0.17 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.05 | 0.29 | 0.06 | -0.10 | 0.22 | 0.48 | -0.22 | 0.39 | -0.06 | -0.25 | -0.23 | -0.18 | -0.20 | 0.35 | 0.42 | -0.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.02 | -0.68% | 0.49% | 3.9% |
| 2 | -0.26 | 0.03 | -0.61% | 0.43% | 3.4% |
| 5 | -0.24 | 0.04 | -0.55% | 0.39% | 3.1% |
| 10 | -0.23 | 0.05 | -0.51% | 0.36% | 2.9% |
| 20 | -0.23 | 0.04 | -0.50% | 0.33% | 2.6% |
| 40 | -0.25 | 0.02 | -0.52% | 0.31% | 2.4% |
| 60 | -0.26 | 0.00 | -0.54% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.05 | 0.06 | 0.05 | 0.04 | 0.04 | 0.03 | 0.04 | 0.04 | 0.02 | 0.02 | 0.01 | 0.01 | 0.01 | 0.00 | 0.01 | 0.02 | 0.01 | 0.02 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | -0.14 | -0.49 | -0.23 | -0.66 | -0.14 | -0.49 |
| 2013 | 0.35 | 1.22 | 0.79 | 1.15 | 0.62 | 1.22 | 0.79 |
| 2014 | -0.31 | 0.13 | -0.29 | -0.12 | -0.59 | 0.13 | -0.29 |
| 2015 | -0.17 | -0.28 | -0.60 | -0.29 | -0.66 | -0.28 | -0.60 |
| 2016 | 0.08 | -1.23 | -1.47 | -0.98 | -1.27 | -1.23 | -1.47 |
| 2017 | 0.72 | 1.31 | 0.97 | 0.88 | 0.46 | 1.31 | 0.97 |
| 2018 | -0.54 | -2.33 | -2.74 | -2.28 | -2.76 | -2.33 | -2.74 |
| 2019 | 0.10 | 0.13 | -0.25 | 0.14 | -0.32 | 0.13 | -0.25 |
| 2020 | 0.49 | 1.16 | 0.94 | 1.03 | 0.83 | 1.16 | 0.94 |
| 2021 | 0.12 | 0.05 | -0.12 | 0.05 | -0.17 | 0.05 | -0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.05

- Top 1% of name-days: -15% of the gross P&L (13% of the absolute contributions); top 10 names: 252%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.06% against 0.10%).
- Against the market: long side 0.07% a year (Sharpe 0.05), short side 0.05% (Sharpe 0.04; positive = its names lagged the market); long share 60%. Raw: long 7.92%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -398% | -0.41% | -0.37 | 0.36 |
| mid | 207% | 0.21% | 0.19 | 0.34 |
| high | 292% | 0.30% | 0.33 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | -0.044% | -43.3% | 2434 |
| SIG@2004-11-16 | SIG | 0.043% | 42.1% | 2517 |
| PI@2016-07-21 | PI | 0.037% | 36.1% | 1113 |
| ANGI@2011-11-17 | ANGI | 0.033% | 32.1% | 2034 |
| TSLA@2010-06-29 | TSLA | 0.033% | 32.1% | 2517 |
| CRC@2014-12-01 | CRC | 0.033% | 31.9% | 943 |
| BOOT@2014-10-30 | BOOT | 0.031% | 30.6% | 1471 |
| SDRL@2010-04-15 | SDRL | 0.031% | 30.2% | 1151 |
| STM@2004-01-02 | STM | 0.031% | 30.0% | 2517 |
| AMD@2004-01-02 | AMD | 0.031% | 29.9% | 1532 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00100 | 295.4% | 0.2960% | 28.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00115 | 145.0% | 0.1668% | 16.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00094 | 172.2% | -0.1626% | -15.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00086 | 168.1% | 0.1445% | 14.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00147 | 98.0% | -0.1439% | -14.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00083 | 171.6% | 0.1426% | 13.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00049 | 281.1% | 0.1382% | 13.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00057 | 230.9% | 0.1324% | 12.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00117 | 110.5% | 0.1290% | 12.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00173 | 74.6% | 0.1289% | 12.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.02

- Top 1% of name-days: -193% of the gross P&L (12% of the absolute contributions); top 10 names: 445%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.10% against 0.06%).
- Against the market: long side 0.10% a year (Sharpe 0.06), short side -0.03% (Sharpe -0.02; positive = its names lagged the market); long share 137%. Raw: long 7.95%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -937% | -0.52% | -0.46 | 0.36 |
| mid | 368% | 0.21% | 0.18 | 0.34 |
| high | 669% | 0.37% | 0.39 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | -0.065% | -116.6% | 2434 |
| SIG@2004-11-16 | SIG | 0.048% | 86.2% | 2517 |
| CRC@2014-12-01 | CRC | 0.037% | 66.0% | 943 |
| PI@2016-07-21 | PI | 0.036% | 65.1% | 1113 |
| TSLA@2010-06-29 | TSLA | 0.035% | 63.3% | 2517 |
| AMHC@2004-01-02 | TVTY | 0.033% | 58.6% | 2517 |
| STM@2004-01-02 | STM | 0.032% | 57.4% | 2517 |
| BOOT@2014-10-30 | BOOT | 0.031% | 56.0% | 1471 |
| RRGB@2004-01-02 | RRGB | 0.030% | 54.7% | 2517 |
| SDRL@2010-04-15 | SDRL | 0.030% | 54.0% | 1151 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00097 | 295.4% | 0.2863% | 51.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00116 | 145.0% | 0.1681% | 30.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00092 | 172.2% | -0.1583% | -28.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00088 | 168.1% | 0.1487% | 26.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00151 | 98.0% | -0.1475% | -26.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00083 | 171.6% | 0.1422% | 25.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00118 | 110.5% | 0.1299% | 23.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00075 | 170.8% | 0.1287% | 23.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00170 | 74.6% | 0.1267% | 22.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00063 | 199.7% | 0.1266% | 22.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | 0.07 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **10,334**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
