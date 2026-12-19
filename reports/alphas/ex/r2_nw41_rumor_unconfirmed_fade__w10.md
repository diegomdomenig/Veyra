# r2_nw41_rumor_unconfirmed_fade__w10

As main, window 10 rows (variant b).

Family NW, catalogue idea NW41; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.50 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.78 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -110% / 32% / -82% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.11 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0046 / -0.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.12 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.60% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.64% / 2.13% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.59 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.04 | 0.10 |
| residual Sharpe after momentum and reversal | 0.50 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.77 |
| rank IC x 100 | -0.02 | 0.02 |
| IC t-stat | -0.11 | 0.10 |
| P&L t-stat, gross, unsmoothed | 0.12 | 0.31 |
| Sharpe, gross, best-net half-life | 0.54 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.35 |
| best-net half-life | 20 | 20 |
| style R² | 0.11 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.56 | **0.50** | -0.00 | 0.07 | 0.01 |
| unsmoothed (h0) | 0.04 | -0.07 | -0.02 | 0.17 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.17 | -0.05 | 0.05 | -0.09 | -0.16 | 0.00 | -0.10 | 0.04 | -0.07 | 0.04 | 0.08 | 0.09 | 0.01 | -0.00 | 0.11 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | 0.04 | -2.99% | 2.91% | 23.1% |
| 2 | -0.22 | 0.29 | -0.91% | 1.82% | 14.4% |
| 5 | 0.02 | 0.45 | 0.07% | 1.30% | 10.4% |
| 10 | 0.19 | 0.56 | 0.59% | 0.92% | 7.3% |
| 20 | 0.22 | 0.54 | 0.60% | 0.64% | 5.1% |
| 40 | 0.06 | 0.34 | 0.17% | 0.48% | 3.8% |
| 60 | -0.07 | 0.20 | -0.17% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.05 | -0.02 | -0.10 | -0.08 | -0.05 | -0.08 | -0.11 | -0.10 | -0.10 | -0.09 | -0.13 | -0.12 | -0.08 | -0.11 | -0.12 | -0.15 | -0.14 | -0.13 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.49 | 2.12 | 1.77 | 1.84 | 1.14 | 1.70 | 1.39 |
| 2013 | -0.55 | 0.20 | -0.22 | -0.26 | -1.15 | -0.33 | -0.67 |
| 2014 | 0.17 | 1.87 | 1.41 | 1.75 | 0.84 | 1.66 | 1.30 |
| 2015 | 0.01 | 0.83 | 0.30 | -1.05 | -1.91 | 1.26 | 0.82 |
| 2016 | -0.31 | 1.06 | 0.61 | 0.14 | -0.63 | 1.26 | 0.91 |
| 2017 | 0.52 | 1.64 | 1.13 | 0.74 | -0.18 | 1.84 | 1.42 |
| 2018 | 0.19 | -0.75 | -1.22 | -0.33 | -1.19 | -0.60 | -0.98 |
| 2019 | 0.69 | 1.46 | 0.99 | 0.95 | 0.06 | 1.41 | 1.02 |
| 2020 | 0.35 | -0.45 | -0.78 | -0.12 | -0.76 | -0.70 | -0.98 |
| 2021 | -0.81 | -0.57 | -0.78 | -1.58 | -1.95 | -0.44 | -0.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.56

- Top 1% of name-days: -110% of the gross P&L (32% of the absolute contributions); top 10 names: -82%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 2.21% against 1.76%).
- Against the market: long side -0.66% a year (Sharpe -0.37), short side 2.42% (Sharpe 0.69; positive = its names lagged the market); long share -37%. Raw: long 7.20%, short -5.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -45% | -0.79% | -0.61 | 0.18 |
| mid | 68% | 1.20% | 0.68 | 0.26 |
| high | 77% | 1.35% | 0.48 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.617% | -35.1% | 2517 |
| GME@2004-01-02 | GME | -0.404% | -23.0% | 2285 |
| AAPL@2004-01-02 | AAPL | -0.228% | -13.0% | 2517 |
| FB@2012-05-18 | FB | -0.194% | -11.1% | 2162 |
| RIMM@2004-01-02 | BB | 0.159% | 9.1% | 2307 |
| NFLX@2004-01-02 | NFLX | -0.152% | -8.6% | 2517 |
| LEAP@2005-06-29 |  | -0.145% | -8.2% | 564 |
| TDSC@2004-01-02 | DDD | 0.135% | 7.7% | 2434 |
| SOLR@2008-07-24 |  | 0.129% | 7.3% | 506 |
| MRNA@2018-12-07 | MRNA | -0.119% | -6.7% | 525 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.01139 | 134.8% | -1.5353% | -8.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01030 | 112.4% | -1.1577% | -6.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.01071 | 103.9% | -1.1128% | -6.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01077 | 95.2% | -1.0252% | -5.8% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | -0.02021 | -49.1% | 0.9935% | 5.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01055 | 92.7% | -0.9783% | -5.6% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.01827 | 52.7% | -0.9629% | -5.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.01220 | 67.9% | -0.8282% | -4.7% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01917 | -41.2% | 0.7897% | 4.5% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.01182 | -60.0% | 0.7092% | 4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: -2510% of the gross P&L (44% of the absolute contributions); top 10 names: -1638%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.86% against 0.17%).
- Against the market: long side -0.20% a year (Sharpe -0.10), short side 0.36% (Sharpe 0.07; positive = its names lagged the market); long share -125%. Raw: long 7.60%, short -7.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -165% | -0.27% | -0.17 | 0.19 |
| mid | 329% | 0.55% | 0.23 | 0.26 |
| high | -64% | -0.11% | -0.03 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.677% | -407.7% | 2505 |
| GME@2004-01-02 | GME | -0.557% | -335.4% | 2273 |
| PLUG@2004-01-02 | PLUG | -0.413% | -248.5% | 430 |
| AAPL@2004-01-02 | AAPL | -0.255% | -153.6% | 2505 |
| NFLX@2004-01-02 | NFLX | -0.223% | -134.6% | 2505 |
| AVII@2004-01-02 | SRPT | -0.206% | -124.1% | 2316 |
| TWTR@2013-11-07 | TWTR | -0.205% | -123.4% | 1791 |
| SOLR@2008-07-24 |  | 0.204% | 122.8% | 506 |
| AMC@2013-12-18 | AMC | -0.198% | -119.1% | 1479 |
| MRNA@2018-12-07 | MRNA | -0.190% | -114.5% | 513 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.03118 | 73.9% | -2.3024% | -138.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.01680 | 134.8% | -2.2652% | -136.6% |  |
| 2021-01-07 | PLUG@2004-01-02 | PLUG | -0.05291 | 35.1% | -1.8579% | -112.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01919 | 92.7% | -1.7790% | -107.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01476 | 95.2% | -1.4059% | -84.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01315 | -92.8% | 1.2203% | 73.6% | yes |
| 2021-03-25 | GME@2004-01-02 | GME | -0.02297 | 52.7% | -1.2103% | -73.0% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | -0.02331 | 51.7% | -1.2049% | -72.7% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | -0.02372 | -49.1% | 1.1660% | 70.3% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.02261 | 51.1% | -1.1551% | -69.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.45 | -0.36 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **78,997**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
