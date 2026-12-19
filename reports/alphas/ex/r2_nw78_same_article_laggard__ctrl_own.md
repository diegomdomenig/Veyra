# r2_nw78_same_article_laggard__ctrl_own

Control (own reversal only): the laggard of each event scores -z_lag / 2.

Family NW, catalogue idea NW78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.64 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.51 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 102% / 37% / 14% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.17 |
| IC t-stat (Newey-West, 10 lags) | 0.54 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0451 / -1.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.91 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.76% |
| daily turnover | 5.2% |
| cost-model cost a year | 1.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.63% / 0.04% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.38 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.32 | 0.23 |
| residual Sharpe after momentum and reversal | 0.64 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.29 |
| rank IC x 100 | 0.12 | 0.13 |
| IC t-stat | 0.54 | 0.84 |
| P&L t-stat, gross, unsmoothed | 0.91 | 0.64 |
| Sharpe, gross, best-net half-life | 0.59 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.59 | **0.64** | -0.06 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.32 | 0.20 | 0.06 | 0.27 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.06 | 0.01 | -0.01 | -0.02 | 0.05 | -0.09 | 0.01 | -0.08 | -0.03 | 0.09 | 0.04 | -0.04 | 0.05 | -0.10 | 0.03 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.02 | 0.32 | -7.64% | 9.80% | 77.8% |
| 2 | -0.66 | 0.27 | -3.67% | 4.93% | 39.1% |
| 5 | -0.49 | 0.22 | -2.19% | 2.92% | 23.1% |
| 10 | -0.31 | 0.24 | -1.19% | 1.85% | 14.7% |
| 20 | -0.09 | 0.35 | -0.28% | 1.18% | 9.4% |
| 40 | 0.15 | 0.51 | 0.45% | 0.79% | 6.3% |
| 60 | 0.27 | 0.59 | 0.76% | 0.66% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | -0.10 | -0.37 | -0.27 | -0.28 | -0.04 | -0.02 | 0.01 | 0.40 | 0.42 | 0.18 | 0.10 | 0.00 | 0.20 | 0.10 | 0.11 | 0.30 | 0.08 | -0.07 | -0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.55 | 1.08 | 0.68 | -0.39 | -1.98 | 1.08 | 0.68 |
| 2013 | -0.11 | 1.08 | 0.62 | -0.05 | -2.32 | 1.08 | 0.62 |
| 2014 | -0.04 | -0.05 | -0.51 | 0.75 | -0.56 | -0.05 | -0.51 |
| 2015 | -0.08 | 0.62 | 0.28 | 0.87 | -1.03 | 0.62 | 0.28 |
| 2016 | -0.35 | 0.94 | 0.55 | 1.07 | -0.16 | 0.94 | 0.55 |
| 2017 | 0.78 | -0.08 | -0.42 | -0.94 | -2.36 | -0.08 | -0.42 |
| 2018 | -0.92 | 0.61 | 0.27 | 1.17 | -0.22 | 0.61 | 0.27 |
| 2019 | 0.58 | 0.83 | 0.52 | -0.16 | -1.55 | 0.83 | 0.52 |
| 2020 | 0.07 | 0.84 | 0.56 | 0.07 | -0.84 | 0.84 | 0.56 |
| 2021 | 0.71 | 0.39 | 0.17 | 0.68 | -0.45 | 0.39 | 0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.59

- Top 1% of name-days: 102% of the gross P&L (37% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.34% against 1.67%).
- Against the market: long side 1.63% a year (Sharpe 0.59), short side 0.04% (Sharpe 0.02; positive = its names lagged the market); long share 97%. Raw: long 9.45%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.37% | 0.32 | 0.15 |
| mid | 35% | 0.58% | 0.38 | 0.21 |
| high | 43% | 0.72% | 0.31 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNAP@2017-03-02 | SNAP | 0.295% | 17.7% | 967 |
| NVAX@2004-01-02 | NVAX | 0.288% | 17.3% | 985 |
| ZM@2019-04-18 | ZM | -0.213% | -12.8% | 442 |
| TSLA@2010-06-29 | TSLA | 0.164% | 9.8% | 2517 |
| BTAI@2018-03-08 | BTAI | 0.157% | 9.4% | 442 |
| MRNA@2018-12-07 | MRNA | -0.152% | -9.1% | 524 |
| WPI@2004-01-02 |  | -0.151% | -9.1% | 2116 |
| SQ@2015-11-19 | SQ | -0.150% | -9.0% | 1279 |
| VIR@2019-10-11 | VIR | -0.141% | -8.5% | 315 |
| NFLX@2004-01-02 | NFLX | 0.139% | 8.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.03646 | 68.6% | 2.5018% | 15.0% |  |
| 2021-02-04 | AMC@2013-12-18 | AMC | 0.05331 | -21.0% | -1.1173% | -6.7% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.01404 | 74.3% | -1.0435% | -6.3% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.01100 | 92.6% | 1.0186% | 6.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00783 | 119.6% | 0.9370% | 5.6% |  |
| 2020-09-01 | ZM@2019-04-18 | ZM | -0.02169 | 40.8% | -0.8845% | -5.3% |  |
| 2021-06-03 | KOSS@2004-01-02 | KOSS | 0.03466 | -24.3% | -0.8418% | -5.1% |  |
| 2021-02-09 | AMC@2013-12-18 | AMC | 0.07572 | -11.0% | -0.8332% | -5.0% |  |
| 2021-02-08 | AMC@2013-12-18 | AMC | 0.08534 | -9.5% | -0.8121% | -4.9% |  |
| 2021-02-23 | AMC@2013-12-18 | AMC | 0.03947 | 17.6% | 0.6929% | 4.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: 91% of the gross P&L (50% of the absolute contributions); top 10 names: 89%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 1.64% against 2.40%).
- Against the market: long side 3.25% a year (Sharpe 0.51), short side -0.91% (Sharpe -0.17; positive = its names lagged the market); long share 139%. Raw: long 11.19%, short -8.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 1.61% | 0.59 | 0.21 |
| mid | 68% | 1.63% | 0.39 | 0.21 |
| high | -35% | -0.84% | -0.13 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWTR@2013-11-07 | TWTR | 0.941% | 39.3% | 1709 |
| ONCE@2015-01-30 |  | -0.647% | -27.0% | 939 |
| FEYE@2013-09-20 | MNDT | 0.600% | 25.0% | 1732 |
| DALw@2007-04-26 | DAL | -0.575% | -24.0% | 2384 |
| TCB@2004-01-02 |  | 0.502% | 20.9% | 2262 |
| AAPL@2004-01-02 | AAPL | 0.456% | 19.0% | 2384 |
| KOSS@2004-01-02 | KOSS | 0.440% | 18.4% | 164 |
| LCC@2005-09-27 | AAL | 0.420% | 17.5% | 2383 |
| GMCR@2004-01-02 |  | -0.404% | -16.9% | 1010 |
| Z@2011-07-20 | Z | 0.394% | 16.4% | 2264 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-23 | TWTR@2013-11-07 | TWTR | 0.27782 | 21.4% | 5.9500% | 24.9% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.05446 | 92.6% | 5.0435% | 21.1% |  |
| 2017-12-11 | ONCE@2015-01-30 | ONCE | 0.13146 | -35.0% | -4.5968% | -19.2% |  |
| 2020-09-01 | ZM@2019-04-18 | ZM | -0.10516 | 40.8% | -4.2890% | -17.9% |  |
| 2020-12-18 | FEYE@2013-09-20 | FEYE | 0.12198 | 33.7% | 4.1141% | 17.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.05723 | 68.6% | 3.9267% | 16.4% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.07075 | -55.0% | 3.8915% | 16.3% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | 0.06549 | -47.8% | -3.1278% | -13.1% |  |
| 2020-03-18 | DALw@2007-04-26 | DAL | 0.11415 | -26.0% | -2.9671% | -12.4% |  |
| 2020-03-24 | LCC@2005-09-27 | AAL | 0.07937 | 35.8% | 2.8419% | 11.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.26 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **86,557**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
