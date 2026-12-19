# r2_an1_rc_quiet_signed__muted12

As muted with the looser cut sign(x) * z1530[k] < 1.2 (about the lower 60%).

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.45** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.26 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.49 / -0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -45% / 21% / -25% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.23 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 0.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / 0.67% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.68 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.08 | 0.01 |
| residual Sharpe after momentum and reversal | 0.26 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.73 |
| rank IC x 100 | 0.05 | 0.07 |
| IC t-stat | 1.23 | 1.51 |
| P&L t-stat, gross, unsmoothed | -0.23 | 0.03 |
| Sharpe, gross, best-net half-life | 0.45 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.45 | **0.26** | 0.04 | 0.10 | 0.05 |
| unsmoothed (h0) | -0.08 | -0.17 | 0.09 | 0.12 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.13 | 0.03 | 0.00 | 0.04 | 0.07 | 0.10 | -0.23 | 0.06 | -0.10 | -0.08 | -0.02 | 0.01 | 0.03 | 0.06 | 0.09 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.26 | -0.08 | -7.39% | 6.68% | 53.1% |
| 2 | -0.96 | -0.18 | -4.57% | 3.48% | 27.7% |
| 5 | -0.69 | -0.03 | -2.55% | 2.18% | 17.3% |
| 10 | -0.42 | 0.15 | -1.24% | 1.42% | 11.3% |
| 20 | -0.15 | 0.34 | -0.35% | 0.91% | 7.2% |
| 40 | 0.01 | 0.44 | 0.02% | 0.61% | 4.9% |
| 60 | 0.04 | 0.45 | 0.07% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.07 | 0.02 | 0.04 | 0.04 | 0.06 | 0.07 | 0.05 | 0.09 | 0.07 | 0.03 | 0.03 | 0.01 | -0.02 | -0.02 | -0.05 | -0.01 | 0.01 | 0.00 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 1.02 | 0.54 | 0.05 | -1.22 | 1.02 | 0.54 |
| 2013 | 0.14 | 0.53 | 0.09 | -0.11 | -1.62 | 0.53 | 0.09 |
| 2014 | 0.00 | 1.99 | 1.53 | -0.16 | -1.50 | 1.99 | 1.53 |
| 2015 | 0.01 | 0.91 | 0.51 | -0.10 | -1.43 | 0.91 | 0.51 |
| 2016 | -0.10 | -1.34 | -1.72 | -0.16 | -1.53 | -1.34 | -1.72 |
| 2017 | 0.12 | 1.79 | 1.31 | 0.90 | -0.48 | 1.79 | 1.31 |
| 2018 | 0.05 | -0.10 | -0.55 | 0.28 | -0.89 | -0.10 | -0.55 |
| 2019 | 0.03 | 0.86 | 0.40 | 0.13 | -1.12 | 0.86 | 0.40 |
| 2020 | 0.08 | -0.95 | -1.27 | -0.47 | -1.31 | -0.95 | -1.27 |
| 2021 | -0.03 | 1.46 | 1.05 | -0.73 | -1.70 | 1.46 | 1.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.45

- Top 1% of name-days: -45% of the gross P&L (21% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.90% against 0.84%).
- Against the market: long side 0.14% a year (Sharpe 0.07), short side 0.67% (Sharpe 0.33; positive = its names lagged the market); long share 17%. Raw: long 8.01%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.09% | 0.12 | 0.12 |
| mid | 16% | 0.13% | 0.10 | 0.31 |
| high | 74% | 0.62% | 0.45 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BRY@2018-07-26 | BRY | -0.136% | -16.3% | 37 |
| ESPR@2013-06-26 | ESPR | 0.133% | 15.9% | 1750 |
| AG@2010-12-15 | AG | -0.125% | -14.9% | 1447 |
| WLL@2004-01-02 | WLL | 0.109% | 13.0% | 1971 |
| HP@2004-01-02 | HP | -0.108% | -12.9% | 2517 |
| SWN@2004-01-02 | SWN | -0.094% | -11.2% | 1697 |
| TRGP@2010-12-07 | TRGP | 0.082% | 9.7% | 2487 |
| AR@2013-10-10 | AR | 0.079% | 9.4% | 1102 |
| YELL@2004-01-02 | YRCW | -0.079% | -9.4% | 1386 |
| FET@2012-04-12 | FET | -0.069% | -8.3% | 1427 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-05 | NBR@2004-01-02 | NBR | 0.04580 | 13.0% | 0.5953% | 7.1% |  |
| 2013-07-09 | YELL@2004-01-02 | YRCW | 0.04115 | 13.7% | 0.5635% | 6.7% |  |
| 2020-08-13 | NBR@2004-01-02 | NBR | 0.03213 | -16.7% | -0.5371% | -6.4% |  |
| 2019-09-16 | WLL@2004-01-02 | WLL | -0.00845 | 48.9% | -0.4136% | -4.9% |  |
| 2021-07-06 | MFS@2016-03-04 | WBT | -0.05059 | 7.9% | -0.4016% | -4.8% |  |
| 2021-07-13 | MFS@2016-03-04 | WBT | -0.05544 | -6.7% | 0.3693% | 4.4% |  |
| 2020-08-18 | NBR@2004-01-02 | NBR | 0.02161 | -17.0% | -0.3676% | -4.4% |  |
| 2014-09-29 | ATHL@2013-08-02 | ATHL | 0.01469 | 24.8% | 0.3644% | 4.4% |  |
| 2012-06-11 | FIO@2011-06-09 | FIO | 0.04671 | -7.8% | -0.3644% | -4.4% |  |
| 2020-03-09 | MRO@2004-01-02 | MRO | -0.00767 | -46.9% | 0.3593% | 4.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.08

- Top 1% of name-days: 619% of the gross P&L (14% of the absolute contributions); top 10 names: 224%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.05% against -0.45%).
- Against the market: long side 0.22% a year (Sharpe 0.04), short side -0.69% (Sharpe -0.14; positive = its names lagged the market); long share -46%. Raw: long 8.13%, short -8.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | -0.24% | -0.09 | 0.10 |
| mid | -51% | 0.23% | 0.06 | 0.30 |
| high | 99% | -0.45% | -0.10 | 0.60 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTSC@2004-01-02 | MTSC | -0.323% | 71.4% | 10 |
| WLL@2004-01-02 | WLL | 0.291% | -64.3% | 290 |
| HP@2004-01-02 | HP | -0.276% | 61.0% | 435 |
| NAV@2004-01-02 | NAV | -0.264% | 58.5% | 87 |
| Z@2011-07-20 | Z | 0.254% | -56.1% | 162 |
| EV@2004-01-02 | EV | 0.241% | -53.4% | 158 |
| SM@2004-01-02 | SM | -0.240% | 53.1% | 281 |
| COG@2004-01-02 | CTRA | -0.235% | 51.9% | 407 |
| MGNX@2013-10-10 | MGNX | -0.232% | 51.2% | 30 |
| ITMN@2004-01-02 | ITMN | -0.231% | 51.0% | 20 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.01838 | 130.4% | -2.3977% | 53.1% |  |
| 2021-08-05 | VNE@2018-07-02 | VNE | 0.07661 | 28.5% | 2.1819% | -48.3% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.05658 | 35.4% | -2.0035% | 44.4% |  |
| 2020-03-13 | EQT@2004-01-02 | EQT | -0.04579 | 37.3% | -1.7090% | 37.8% |  |
| 2012-08-07 | FOSL@2004-01-02 | FOSL | 0.05271 | 31.5% | 1.6601% | -36.8% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.03403 | 48.1% | 1.6384% | -36.3% |  |
| 2020-03-12 | MTSC@2004-01-02 | MTSC | 0.08355 | -19.4% | -1.6183% | 35.8% |  |
| 2020-03-24 | ENPH@2012-03-30 | ENPH | 0.06145 | 24.8% | 1.5255% | -33.8% |  |
| 2021-11-09 | FIVN@2014-04-04 | FIVN | -0.09760 | 14.5% | -1.4124% | 31.3% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.02585 | -53.9% | -1.3926% | 30.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.17 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **87,313**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
