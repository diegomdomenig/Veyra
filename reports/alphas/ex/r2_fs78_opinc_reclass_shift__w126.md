# r2_fs78_opinc_reclass_shift__w126

As the main score, events of the last 126 sessions.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **-0.02** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.09 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.05 / -0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1400% / 54% / 1490% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.62 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0073 / -1.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.17 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | -0.82% |
| daily turnover | 4.1% |
| cost-model cost a year | 2.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.06% / -0.00% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.02 | -0.01 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.05 | -0.02 |
| residual Sharpe after momentum and reversal | -0.09 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | -0.05 | -0.05 |
| rank IC x 100 | 0.33 | 0.39 |
| IC t-stat | 1.62 | 2.12 |
| P&L t-stat, gross, unsmoothed | -0.17 | -0.07 |
| Sharpe, gross, best-net half-life | -0.02 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.15 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | -0.02 | **-0.09** | 0.04 | 0.08 | 0.01 |
| unsmoothed (h0) | -0.05 | -0.13 | 0.04 | 0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.01 | 0.06 | -0.06 | -0.01 | 0.02 | 0.03 | -0.06 | 0.06 | -0.01 | -0.07 | -0.03 | -0.05 | -0.02 | 0.04 | 0.02 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | -0.05 | -1.07% | 0.62% | 5.0% |
| 2 | -0.19 | -0.02 | -0.82% | 0.51% | 4.1% |
| 5 | -0.21 | -0.04 | -0.88% | 0.46% | 3.7% |
| 10 | -0.24 | -0.08 | -1.02% | 0.44% | 3.5% |
| 20 | -0.25 | -0.09 | -1.03% | 0.40% | 3.2% |
| 40 | -0.24 | -0.08 | -0.91% | 0.36% | 2.9% |
| 60 | -0.21 | -0.04 | -0.74% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.35 | 0.33 | 0.29 | 0.34 | 0.38 | 0.36 | 0.34 | 0.32 | 0.40 | 0.40 | 0.38 | 0.39 | 0.28 | 0.26 | 0.32 | 0.28 | 0.29 | 0.30 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.41 | 0.36 | 0.11 | -0.06 | -0.34 | 0.36 | 0.11 |
| 2013 | -0.04 | -0.73 | -1.03 | -0.68 | -1.01 | -0.73 | -1.03 |
| 2014 | 0.30 | 0.64 | 0.39 | 0.73 | 0.44 | 0.64 | 0.39 |
| 2015 | 0.91 | 0.99 | 0.79 | 0.93 | 0.70 | 0.99 | 0.79 |
| 2016 | 0.12 | -1.11 | -1.28 | -1.08 | -1.28 | -1.11 | -1.28 |
| 2017 | 0.02 | 2.34 | 2.13 | 2.31 | 2.07 | 2.34 | 2.13 |
| 2018 | -0.12 | -1.71 | -1.94 | -1.78 | -2.05 | -1.71 | -1.94 |
| 2019 | -0.40 | 0.12 | -0.04 | 0.18 | 0.01 | 0.12 | -0.04 |
| 2020 | 0.73 | -0.42 | -0.55 | -0.50 | -0.66 | -0.42 | -0.55 |
| 2021 | 1.98 | -0.17 | -0.31 | -0.14 | -0.30 | -0.17 | -0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe -0.02

- Top 1% of name-days: 1400% of the gross P&L (54% of the absolute contributions); top 10 names: 1490%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.23% against -0.08%).
- Against the market: long side -0.06% a year (Sharpe -0.02), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 98%. Raw: long 6.69%, short -6.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1673% | 1.35% | 0.47 | 0.29 |
| mid | 523% | -0.42% | -0.16 | 0.31 |
| high | 1250% | -1.01% | -0.46 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DAR@2004-01-02 | DAR | -0.625% | 771.9% | 2296 |
| EB@2018-09-20 | EB | 0.539% | -665.7% | 532 |
| LEN@2004-01-02 | LEN | -0.403% | 497.4% | 2291 |
| NBR@2004-01-02 | NBR | 0.389% | -480.0% | 1958 |
| IP@2004-01-02 | IP | -0.312% | 384.7% | 1711 |
| DGI@2009-05-14 |  | 0.280% | -345.8% | 1385 |
| RICE@2014-01-24 |  | -0.278% | 343.2% | 686 |
| AXK@2004-01-02 | AXDX | -0.276% | 340.9% | 1185 |
| TLRY@2018-07-19 | TLRY | -0.268% | 331.3% | 551 |
| MU@2004-01-02 | MU | -0.253% | 312.5% | 2296 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-11-09 | EB@2018-09-20 | EB | 0.05903 | 32.2% | 1.9016% | -235.1% |  |
| 2021-09-09 | GEVO@2011-02-09 | GEVO | 0.04522 | 37.1% | 1.6791% | -207.6% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.04458 | -33.3% | 1.4828% | -183.3% |  |
| 2021-04-08 | PTC@2004-01-02 | PAR | 0.05217 | 25.5% | 1.3303% | -164.5% |  |
| 2021-11-08 | CRON@2018-02-27 | CRON | -0.04636 | 25.7% | -1.1894% | 147.0% |  |
| 2021-07-28 | TLRY@2018-07-19 | TLRY | 0.04522 | 25.8% | 1.1651% | -144.0% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.02276 | 46.8% | -1.0658% | 131.8% |  |
| 2016-02-26 | HSC@2004-01-02 | HSC | -0.02852 | -37.3% | 1.0639% | -131.5% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | -0.02188 | -44.6% | 0.9771% | -120.8% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.02081 | -45.8% | -0.9542% | 118.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.05

- Top 1% of name-days: 514% of the gross P&L (54% of the absolute contributions); top 10 names: 537%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.40% against -0.22%).
- Against the market: long side 0.10% a year (Sharpe 0.03), short side -0.30% (Sharpe -0.08; positive = its names lagged the market); long share -48%. Raw: long 6.45%, short -6.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -588% | 1.28% | 0.44 | 0.28 |
| mid | 168% | -0.37% | -0.14 | 0.31 |
| high | 520% | -1.13% | -0.52 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DAR@2004-01-02 | DAR | -0.581% | 266.5% | 2261 |
| EB@2018-09-20 | EB | 0.497% | -227.9% | 517 |
| NBR@2004-01-02 | NBR | 0.399% | -182.9% | 1935 |
| LEN@2004-01-02 | LEN | -0.384% | 175.9% | 2260 |
| PLUG@2004-01-02 | PLUG | -0.303% | 138.9% | 391 |
| RICE@2014-01-24 |  | -0.291% | 133.5% | 686 |
| DGI@2009-05-14 |  | 0.289% | -132.6% | 1377 |
| AXK@2004-01-02 | AXDX | -0.276% | 126.4% | 1172 |
| IP@2004-01-02 | IP | -0.265% | 121.5% | 1690 |
| MU@2004-01-02 | MU | -0.256% | 117.5% | 2261 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-11-09 | EB@2018-09-20 | EB | 0.05911 | 32.2% | 1.9043% | -87.4% |  |
| 2021-09-09 | GEVO@2011-02-09 | GEVO | 0.04559 | 37.1% | 1.6930% | -77.7% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.04459 | -33.3% | 1.4829% | -68.1% |  |
| 2021-04-08 | PTC@2004-01-02 | PAR | 0.05533 | 25.5% | 1.4107% | -64.7% |  |
| 2021-11-08 | CRON@2018-02-27 | CRON | -0.04917 | 25.7% | -1.2616% | 57.9% |  |
| 2021-07-28 | TLRY@2018-07-19 | TLRY | 0.04523 | 25.8% | 1.1655% | -53.5% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.02420 | -45.8% | -1.1097% | 50.9% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.02260 | 46.8% | -1.0585% | 48.6% |  |
| 2016-02-26 | HSC@2004-01-02 | HSC | -0.02810 | -37.3% | 1.0479% | -48.1% |  |
| 2020-08-06 | ASPS@2009-08-10 | ASPS | 0.03174 | -30.5% | -0.9669% | 44.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.19 | 0.67 |

## Trials

Trials in this window, every evaluation counted: **38,656**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
