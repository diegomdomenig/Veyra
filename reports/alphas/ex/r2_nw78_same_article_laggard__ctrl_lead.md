# r2_nw78_same_article_laggard__ctrl_lead

Control (partner only): the laggard of each event scores z_lead / 2.

Family NW, catalogue idea NW78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.24** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.22 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.27 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 126% / 50% / -19% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.14 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0121 / -0.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.55 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.71 |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.90% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.61% / -0.64% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.20 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.19 | 0.12 |
| residual Sharpe after momentum and reversal | 0.22 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.24 |
| rank IC x 100 | -0.03 | -0.05 |
| IC t-stat | -0.14 | -0.30 |
| P&L t-stat, gross, unsmoothed | 0.55 | 0.33 |
| Sharpe, gross, best-net half-life | -0.01 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.24 | **0.22** | -0.03 | 0.05 | 0.00 |
| unsmoothed (h0) | 0.19 | 0.14 | 0.00 | 0.13 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.00 | 0.07 | -0.09 | 0.11 | 0.00 | -0.00 | 0.02 | 0.02 | -0.07 | -0.05 | 0.01 | -0.05 | -0.01 | 0.02 | 0.03 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.16 | 0.19 | -8.52% | 9.71% | 77.1% |
| 2 | -0.71 | 0.24 | -3.84% | 4.87% | 38.6% |
| 5 | -0.62 | 0.09 | -2.70% | 2.85% | 22.6% |
| 10 | -0.57 | -0.00 | -2.05% | 1.79% | 14.2% |
| 20 | -0.50 | -0.06 | -1.56% | 1.13% | 9.0% |
| 40 | -0.41 | -0.04 | -1.12% | 0.76% | 6.1% |
| 60 | -0.34 | -0.01 | -0.90% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.03 | -0.22 | -0.36 | -0.51 | -0.40 | -0.31 | -0.24 | 0.04 | 0.10 | -0.15 | -0.06 | 0.02 | -0.05 | -0.17 | -0.24 | -0.12 | -0.06 | 0.35 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.60 | -0.11 | -1.15 | -0.52 | -2.12 | 0.62 | 0.18 |
| 2013 | -0.83 | -0.25 | -1.81 | 0.07 | -2.15 | 1.01 | 0.48 |
| 2014 | -0.29 | 0.16 | -1.15 | 0.31 | -1.19 | -0.50 | -1.03 |
| 2015 | -0.31 | -0.42 | -1.58 | -0.84 | -2.64 | -1.35 | -1.79 |
| 2016 | -0.53 | 0.02 | -1.22 | -1.26 | -2.49 | 0.60 | 0.19 |
| 2017 | 0.73 | 0.87 | -0.29 | 1.01 | -0.62 | -0.13 | -0.52 |
| 2018 | -0.56 | 1.31 | 0.31 | 1.64 | 0.29 | 0.06 | -0.29 |
| 2019 | -0.25 | -0.97 | -1.82 | -1.76 | -3.26 | -1.59 | -1.93 |
| 2020 | 0.10 | 0.41 | -0.16 | 1.20 | 0.34 | 0.50 | 0.26 |
| 2021 | 1.04 | 0.96 | 0.19 | 1.14 | -0.05 | 0.32 | 0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.24

- Top 1% of name-days: 126% of the gross P&L (50% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 1.37% against 1.27%).
- Against the market: long side 0.78% a year (Sharpe 0.19), short side 0.71% (Sharpe 0.16; positive = its names lagged the market); long share 52%. Raw: long 8.50%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -37% | -0.47% | -0.22 | 0.19 |
| mid | 60% | 0.77% | 0.25 | 0.21 |
| high | 77% | 0.98% | 0.22 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BA@2004-01-02 | BA | -0.405% | -31.8% | 2512 |
| ZM@2019-04-18 | ZM | -0.359% | -28.2% | 440 |
| TCB@2004-01-02 |  | -0.326% | -25.6% | 2385 |
| PCG@2004-01-02 | PCG | 0.299% | 23.5% | 2512 |
| NVAX@2004-01-02 | NVAX | 0.296% | 23.3% | 983 |
| KSS@2004-01-02 | KSS | 0.259% | 20.3% | 2512 |
| SGMS@2004-01-02 | SGMS | 0.249% | 19.6% | 2512 |
| UAUA@2006-02-02 | UAL | -0.248% | -19.5% | 2512 |
| TSLA@2010-06-29 | TSLA | -0.242% | -19.0% | 2512 |
| LCC@2005-09-27 | AAL | 0.239% | 18.8% | 2511 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-01 | ZM@2019-04-18 | ZM | -0.09074 | 40.8% | -3.7008% | -29.1% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.03812 | 92.6% | -3.5306% | -27.8% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.05079 | 68.6% | 3.4850% | 27.4% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.06419 | 37.5% | 2.4059% | 18.9% |  |
| 2020-03-24 | LCC@2005-09-27 | AAL | 0.06277 | 35.8% | 2.2474% | 17.7% |  |
| 2020-12-18 | FEYE@2013-09-20 | FEYE | -0.06574 | 33.7% | -2.2172% | -17.4% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | -0.04452 | -47.8% | 2.1261% | 16.7% |  |
| 2020-04-17 | SSP@2004-01-02 | SSP | -0.07965 | 24.0% | -1.9121% | -15.0% |  |
| 2020-03-18 | DALw@2007-04-26 | DAL | -0.06849 | -26.0% | 1.7803% | 14.0% |  |
| 2017-12-11 | ONCE@2015-01-30 | ONCE | -0.04659 | -35.0% | 1.6293% | 12.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.19

- Top 1% of name-days: 94% of the gross P&L (50% of the absolute contributions); top 10 names: 80%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 1.22% against 1.43%).
- Against the market: long side 3.24% a year (Sharpe 0.61), short side -1.77% (Sharpe -0.29; positive = its names lagged the market); long share 220%. Raw: long 11.10%, short -9.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -23% | -0.33% | -0.12 | 0.21 |
| mid | 27% | 0.39% | 0.09 | 0.21 |
| high | 96% | 1.37% | 0.22 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWTR@2013-11-07 | TWTR | -0.926% | -64.8% | 1709 |
| TSLA@2010-06-29 | TSLA | -0.586% | -41.0% | 2384 |
| BA@2004-01-02 | BA | -0.550% | -38.5% | 2384 |
| APO@2011-03-30 | APO | 0.509% | 35.6% | 533 |
| KOSS@2004-01-02 | KOSS | 0.503% | 35.2% | 164 |
| GME@2004-01-02 | GME | 0.483% | 33.8% | 2169 |
| AMZN@2004-01-02 | AMZN | 0.478% | 33.4% | 2384 |
| VRX@2004-01-02 | BHC | 0.442% | 30.9% | 2384 |
| ONCE@2015-01-30 |  | 0.405% | 28.4% | 939 |
| TACX@2004-01-27 | HMNY | 0.389% | 27.2% | 79 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-23 | TWTR@2013-11-07 | TWTR | -0.27782 | 21.4% | -5.9500% | -41.7% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.06916 | 68.6% | 4.7453% | 33.3% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.11419 | 37.5% | 4.2801% | 30.0% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.04292 | 92.6% | -3.9747% | -27.9% |  |
| 2020-09-01 | ZM@2019-04-18 | ZM | -0.08919 | 40.8% | -3.6375% | -25.5% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.06396 | -55.0% | 3.5180% | 24.7% |  |
| 2020-12-18 | FEYE@2013-09-20 | FEYE | -0.10399 | 33.7% | -3.5075% | -24.6% |  |
| 2017-12-11 | ONCE@2015-01-30 | ONCE | -0.09361 | -35.0% | 3.2735% | 22.9% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | -0.06261 | -47.8% | 2.9904% | 21.0% |  |
| 2020-03-24 | LCC@2005-09-27 | AAL | 0.06618 | 35.8% | 2.3695% | 16.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.08 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **86,515**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
