# r2_fc12_expected_sue_next__er2

F = 0.35 sue + 0.20 sue[1] + 0.10 sue[2] - 0.25 sue[3] (seasonal EPS surprises, each clipped +-3, all public by the latest release), in the w = 15 pre-release window with the expected date from last year's spacing: t_R(q) + (t_R(q-3) - t_R(q-4)); at least 50 names.

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.24 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.42 / 0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 26% / 8% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 1.86 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 1.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.32 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -1.21 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 11.5% |
| cost-model cost a year | 4.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / 0.48% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.28 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.11 | -0.03 |
| residual Sharpe after momentum and reversal | 0.24 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.26 |
| rank IC x 100 | 0.10 | 0.13 |
| IC t-stat | 1.86 | 2.24 |
| P&L t-stat, gross, unsmoothed | 0.32 | -0.08 |
| Sharpe, gross, best-net half-life | 0.44 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.31 |
| best-net half-life | 5 | 5 |
| style R² | 0.18 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.44 | **0.24** | 0.22 | 0.07 | 0.16 |
| unsmoothed (h0) | 0.11 | -0.01 | 0.22 | 0.07 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.10 | -0.01 | -0.02 | 0.00 | -0.04 | 0.32 | -0.11 | 0.04 | 0.13 | -0.13 | -0.12 | 0.02 | -0.03 | 0.18 | 0.18 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | 0.11 | -3.81% | 4.12% | 32.7% |
| 2 | -0.38 | 0.25 | -1.60% | 2.43% | 19.3% |
| 5 | -0.22 | 0.44 | -0.56% | 1.45% | 11.5% |
| 10 | -0.27 | 0.36 | -0.49% | 0.89% | 7.0% |
| 20 | -0.31 | 0.19 | -0.50% | 0.56% | 4.5% |
| 40 | -0.39 | 0.04 | -0.62% | 0.43% | 3.4% |
| 60 | -0.40 | 0.00 | -0.64% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.11 | 0.09 | 0.10 | 0.12 | 0.14 | 0.09 | 0.13 | 0.09 | 0.10 | 0.09 | 0.17 | 0.13 | 0.12 | 0.13 | 0.15 | 0.17 | 0.18 | 0.18 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 1.89 | 1.02 | 0.50 | -0.52 | 1.89 | 1.02 |
| 2013 | 0.16 | -0.07 | -0.98 | -1.89 | -3.06 | -0.07 | -0.98 |
| 2014 | -0.07 | -0.12 | -0.98 | -0.32 | -1.31 | -0.12 | -0.98 |
| 2015 | 0.34 | 1.20 | 0.55 | 1.24 | 0.41 | 1.20 | 0.55 |
| 2016 | 0.05 | 0.58 | -0.05 | 0.62 | -0.20 | 0.58 | -0.05 |
| 2017 | 0.37 | 0.65 | -0.07 | 0.70 | -0.19 | 0.65 | -0.07 |
| 2018 | -0.04 | 1.29 | 0.56 | 0.75 | -0.11 | 1.29 | 0.56 |
| 2019 | -0.28 | 0.09 | -0.61 | -0.10 | -1.01 | 0.09 | -0.61 |
| 2020 | 0.17 | -0.76 | -1.16 | -1.31 | -2.04 | -0.76 | -1.16 |
| 2021 | 0.13 | 0.66 | 0.06 | 0.56 | -0.31 | 0.66 | 0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.44

- Top 1% of name-days: 53% of the gross P&L (26% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.04% against 1.14%).
- Against the market: long side 0.65% a year (Sharpe 0.28), short side 0.48% (Sharpe 0.23; positive = its names lagged the market); long share 57%. Raw: long 8.20%, short -7.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 0.81% | 0.53 | 0.29 |
| mid | 48% | 0.54% | 0.36 | 0.31 |
| high | -19% | -0.22% | -0.14 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZUMZ@2005-05-06 | ZUMZ | 0.158% | 13.9% | 2029 |
| CTRN@2005-05-18 | CTRN | 0.136% | 12.0% | 1762 |
| BAC@2004-01-02 | BAC | -0.109% | -9.6% | 2428 |
| SFIX@2017-11-17 | SFIX | -0.106% | -9.3% | 527 |
| CONN@2004-01-02 | CONN | 0.103% | 9.1% | 1593 |
| KFY@2004-01-02 | KFY | 0.096% | 8.5% | 2145 |
| ANF@2004-01-02 | ANF | -0.095% | -8.3% | 2202 |
| PRGS@2004-01-02 | PRGS | -0.091% | -8.1% | 2084 |
| LAKE@2004-01-02 | LAKE | 0.090% | 7.9% | 483 |
| AEOS@2004-01-02 | AEO | -0.089% | -7.9% | 2112 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00998 | 85.2% | 0.8500% | 7.5% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.02343 | -29.9% | -0.7012% | -6.2% |  |
| 2020-12-08 | SFIX@2017-11-17 | SFIX | -0.01494 | 39.2% | -0.5863% | -5.2% |  |
| 2016-06-16 | KFY@2004-01-02 | KFY | -0.02817 | -19.1% | 0.5386% | 4.7% |  |
| 2021-12-07 | AVAV@2007-01-23 | AVAV | -0.01931 | -27.5% | 0.5306% | 4.7% |  |
| 2018-12-13 | MW@2004-01-02 | TLRD | -0.01583 | -29.8% | 0.4723% | 4.2% |  |
| 2017-09-08 | ZUMZ@2005-05-06 | ZUMZ | 0.01950 | 23.5% | 0.4579% | 4.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00365 | 124.5% | 0.4545% | 4.0% |  |
| 2020-12-22 | SPWH@2014-04-17 | SPWH | 0.01138 | 39.6% | 0.4507% | 4.0% |  |
| 2019-06-05 | GME@2004-01-02 | GME | -0.01259 | -35.5% | 0.4474% | 3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.11

- Top 1% of name-days: 64% of the gross P&L (28% of the absolute contributions); top 10 names: 48%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.59% against 0.53%).
- Against the market: long side -0.18% a year (Sharpe -0.04), short side 0.69% (Sharpe 0.16; positive = its names lagged the market); long share -36%. Raw: long 8.00%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 307% | 1.64% | 0.50 | 0.26 |
| mid | -79% | -0.42% | -0.14 | 0.28 |
| high | -128% | -0.68% | -0.25 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DSW@2005-06-29 | DBI | -0.539% | -101.1% | 367 |
| ANF@2004-01-02 | ANF | -0.390% | -73.2% | 585 |
| LE@2014-04-07 | LE | 0.373% | 69.9% | 346 |
| ZUMZ@2005-05-06 | ZUMZ | 0.316% | 59.3% | 489 |
| GIII@2004-01-02 | GIII | 0.310% | 58.2% | 496 |
| FL@2004-01-02 | FL | -0.267% | -50.1% | 557 |
| RAD@2004-01-02 | RAD | 0.231% | 43.4% | 228 |
| OMER@2009-10-08 | OMER | 0.221% | 41.4% | 409 |
| GCO@2004-01-02 | GCO | 0.201% | 37.8% | 522 |
| AEOS@2004-01-02 | AEO | -0.198% | -37.1% | 541 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.06450 | -29.9% | -1.9303% | -36.3% |  |
| 2019-12-11 | PLAB@2004-01-02 | PLAB | -0.08285 | 20.4% | -1.6872% | -31.7% |  |
| 2021-12-07 | AVAV@2007-01-23 | AVAV | -0.05500 | -27.5% | 1.5113% | 28.4% |  |
| 2012-11-27 | RAH@2004-01-02 | RAH | 0.05513 | 26.4% | 1.4577% | 27.4% |  |
| 2020-03-18 | SIG@2004-11-16 | SIG | 0.04356 | -33.0% | -1.4387% | -27.0% |  |
| 2019-12-06 | GCO@2004-01-02 | GCO | -0.04237 | 32.3% | -1.3673% | -25.7% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | 0.03283 | -39.9% | -1.3099% | -24.6% |  |
| 2020-03-17 | DSW@2005-06-29 | DBI | 0.03888 | -31.4% | -1.2220% | -23.0% |  |
| 2020-03-18 | RSC@2004-01-02 | REX | -0.03550 | -34.4% | 1.2196% | 22.9% |  |
| 2019-06-05 | GME@2004-01-02 | GME | -0.03367 | -35.5% | 1.1968% | 22.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.12 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **61,224**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
