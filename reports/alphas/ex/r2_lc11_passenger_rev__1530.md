# r2_lc11_passenger_rev__1530

[1530]: articles known on t, moves close(t-1)->15:30 of t, own-news test on t and t-1; minus the same-sign passenger move.

Family LC, catalogue idea LC11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.07** |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.06 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.01 / -0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -336% / 38% / -342% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 1.30 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0378 / -1.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.22 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.64 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -1.47 |
| annual return, net of 5 bps | -1.67% |
| daily turnover | 10.1% |
| cost-model cost a year | 3.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.53% / 0.37% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | 0.08 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.07 | -0.20 |
| residual Sharpe after momentum and reversal | -0.06 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | -0.01 | 0.01 |
| rank IC x 100 | 0.31 | -0.01 |
| IC t-stat | 1.30 | -0.06 |
| P&L t-stat, gross, unsmoothed | -0.22 | -0.64 |
| Sharpe, gross, best-net half-life | -0.05 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 | -0.49 |
| best-net half-life | 20 | 10 |
| style R² | 0.04 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.07 | **-0.06** | 0.00 | 0.14 | 0.02 |
| unsmoothed (h0) | -0.07 | -0.03 | -0.06 | -0.10 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.07 | 0.01 | 0.04 | -0.06 | 0.04 | -0.06 | -0.13 | 0.03 | -0.05 | 0.00 | 0.05 | 0.06 | 0.07 | 0.01 | 0.04 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.26 | -0.07 | -20.47% | 19.62% | 155.7% |
| 2 | -1.50 | -0.11 | -7.53% | 6.74% | 53.5% |
| 5 | -0.96 | 0.02 | -3.61% | 3.45% | 27.4% |
| 10 | -0.64 | 0.07 | -2.08% | 2.06% | 16.3% |
| 20 | -0.61 | -0.05 | -1.67% | 1.28% | 10.1% |
| 40 | -0.62 | -0.17 | -1.56% | 0.87% | 6.9% |
| 60 | -0.63 | -0.24 | -1.58% | 0.73% | 5.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.21 | -0.24 | -0.24 | -0.17 | 0.20 | -0.35 | 0.03 | 0.23 | 0.46 | 0.28 | -0.37 | -0.18 | 0.00 | 0.24 | 0.22 | 0.15 | 0.22 | 0.04 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | 0.72 | -0.30 | -0.71 | -3.87 | 0.55 | -0.22 |
| 2013 | 1.00 | 1.00 | 0.03 | 0.39 | -2.21 | 0.90 | 0.17 |
| 2014 | 0.74 | 0.16 | -0.92 | -0.08 | -2.93 | 0.29 | -0.46 |
| 2015 | 0.32 | -0.89 | -1.72 | -1.44 | -4.17 | -0.82 | -1.47 |
| 2016 | -0.67 | 1.14 | 0.06 | 0.11 | -2.61 | 1.38 | 0.59 |
| 2017 | -0.25 | 1.88 | 0.96 | 0.49 | -1.01 | 2.03 | 1.31 |
| 2018 | 0.77 | 0.83 | -0.01 | 0.14 | -1.98 | 0.93 | 0.25 |
| 2019 | 0.86 | -1.79 | -2.55 | 0.03 | -2.49 | -1.46 | -2.09 |
| 2020 | 0.21 | 0.07 | -0.33 | -0.97 | -2.52 | -0.58 | -0.98 |
| 2021 | 0.41 | -0.87 | -1.31 | 0.97 | -0.95 | -1.35 | -1.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.07

- Top 1% of name-days: -336% of the gross P&L (38% of the absolute contributions); top 10 names: -342%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.03% against 0.22%).
- Against the market: long side -0.49% a year (Sharpe -0.19), short side 0.69% (Sharpe 0.25; positive = its names lagged the market); long share -245%. Raw: long 7.37%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.05% | 0.04 | 0.18 |
| mid | 374% | 0.83% | 0.41 | 0.24 |
| high | -298% | -0.66% | -0.24 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APHA@2018-11-02 |  | -0.584% | -263.2% | 143 |
| TLRY@2018-07-19 | TLRY | 0.382% | 172.1% | 587 |
| AMBA@2012-10-10 | AMBA | -0.149% | -67.2% | 2078 |
| FDX@2004-01-02 | FDX | -0.147% | -66.4% | 2517 |
| VRX@2004-01-02 | BHC | -0.134% | -60.4% | 2517 |
| MARA@2014-07-28 | MARA | 0.130% | 58.7% | 251 |
| GEB@2004-01-02 | INO | -0.130% | -58.5% | 1305 |
| GOOGL@2014-04-03 | GOOGL | -0.123% | -55.4% | 1533 |
| RYAM@2014-06-30 | RYAM | -0.121% | -54.7% | 881 |
| GM@2010-11-18 | GM | 0.118% | 53.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-11-05 | TLRY@2018-07-19 | TLRY | 0.10422 | 30.3% | 3.1614% | 142.7% |  |
| 2021-01-06 | APHA@2018-11-02 | APHA | -0.14126 | 11.9% | -1.6763% | -75.7% |  |
| 2020-11-06 | TLRY@2018-07-19 | TLRY | 0.06826 | 23.1% | 1.5800% | 71.3% |  |
| 2021-01-14 | APHA@2018-11-02 | APHA | -0.05406 | 21.1% | -1.1407% | -51.5% |  |
| 2014-11-05 | ZU@2013-11-15 | ZU | 0.05071 | -21.7% | -1.0999% | -49.6% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.01462 | 74.1% | 1.0836% | 48.9% |  |
| 2021-08-09 | AXSM@2015-11-19 | AXSM | -0.02139 | -46.5% | 0.9948% | 44.9% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | 0.01662 | -48.0% | -0.7980% | -36.0% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.02151 | -35.8% | 0.7704% | 34.8% |  |
| 2015-11-06 | BCEI@2011-12-15 | BCEI | -0.03514 | 21.6% | -0.7577% | -34.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.07

- Top 1% of name-days: 171% of the gross P&L (55% of the absolute contributions); top 10 names: 157%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -1.25% against -0.63%).
- Against the market: long side -1.51% a year (Sharpe -0.23), short side 0.87% (Sharpe 0.11; positive = its names lagged the market); long share 238%. Raw: long 6.67%, short -7.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -168% | 1.06% | 0.26 | 0.21 |
| mid | -323% | 2.03% | 0.34 | 0.23 |
| high | 591% | -3.72% | -0.56 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 0.755% | -119.7% | 1520 |
| NRG@2004-03-25 | NRG | -0.735% | 116.6% | 2219 |
| NVAX@2004-01-02 | NVAX | -0.599% | 95.0% | 867 |
| LEVI@2019-03-21 | LEVI | -0.507% | 80.5% | 344 |
| UAA@2016-12-07 | UAA | 0.465% | -73.8% | 823 |
| PBYI@2012-10-19 | PBYI | -0.450% | 71.4% | 1712 |
| SSYS@2004-01-02 | SSYS | 0.442% | -70.1% | 2219 |
| ZYNE@2015-08-05 | ZYNE | 0.432% | -68.5% | 547 |
| FDX@2004-01-02 | FDX | -0.397% | 63.0% | 2219 |
| GOOGL@2014-04-03 | GOOGL | -0.394% | 62.6% | 1314 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.10483 | 74.1% | 7.7726% | -123.4% |  |
| 2017-07-12 | NRG@2004-03-25 | NRG | -0.24946 | 29.4% | -7.3308% | 116.4% |  |
| 2020-11-27 | NVAX@2004-01-02 | NVAX | -0.26695 | 22.5% | -6.0076% | 95.4% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | 0.09493 | -48.0% | -4.5572% | 72.4% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | -0.07773 | -55.7% | 4.3301% | -68.8% |  |
| 2020-07-15 | UAA@2016-12-07 | UAA | 0.46320 | 8.9% | 4.1086% | -65.3% |  |
| 2016-04-15 | SSYS@2004-01-02 | SSYS | -0.29417 | -13.2% | 3.8789% | -61.6% |  |
| 2020-04-08 | LEVI@2019-03-21 | LEVI | -0.39572 | 9.3% | -3.6903% | 58.6% |  |
| 2017-09-14 | TEAM@2015-12-10 | TEAM | 0.42566 | 8.1% | 3.4360% | -54.6% |  |
| 2020-07-01 | FDX@2004-01-02 | FDX | -0.28053 | 11.7% | -3.2891% | 52.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.49 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **13,848**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
