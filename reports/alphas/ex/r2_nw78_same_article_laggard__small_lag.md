# r2_nw78_same_article_laggard__small_lag

As main, events where the laggard's market cap at the close of k is below the leader's.

Family NW, catalogue idea NW78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.28 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.24 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 244% / 42% / 158% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.29 |
| IC t-stat (Newey-West, 10 lags) | -0.73 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.60% / -0.69% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 70% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.35 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.24 | 0.27 |
| residual Sharpe after momentum and reversal | 0.28 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.31 |
| rank IC x 100 | -0.21 | -0.25 |
| IC t-stat | -0.73 | -1.43 |
| P&L t-stat, gross, unsmoothed | 0.74 | 0.79 |
| Sharpe, gross, best-net half-life | 0.28 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.28 | **0.28** | -0.01 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.24 | 0.21 | 0.01 | 0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.02 | 0.04 | 0.01 | 0.03 | -0.01 | -0.00 | 0.02 | 0.02 | -0.02 | -0.05 | -0.00 | -0.02 | -0.01 | 0.04 | 0.01 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | 0.24 | -5.00% | 6.97% | 55.3% |
| 2 | -0.50 | 0.06 | -3.78% | 4.01% | 31.8% |
| 5 | -0.33 | 0.08 | -2.06% | 2.28% | 18.1% |
| 10 | -0.16 | 0.17 | -0.81% | 1.43% | 11.3% |
| 20 | -0.12 | 0.16 | -0.53% | 0.95% | 7.5% |
| 40 | -0.06 | 0.20 | -0.21% | 0.68% | 5.4% |
| 60 | 0.03 | 0.28 | 0.10% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.13 | -0.17 | -0.29 | -0.60 | -0.72 | -0.93 | -0.55 | -0.23 | 0.05 | 0.05 | 0.07 | -0.10 | -0.02 | 0.01 | 0.03 | 0.14 | 0.28 | 0.37 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.70 | 0.44 | 0.10 | -0.37 | -1.02 | 0.44 | 0.10 |
| 2013 | -0.84 | 0.15 | -0.22 | -0.48 | -1.70 | 0.15 | -0.22 |
| 2014 | 0.28 | 0.20 | -0.20 | 1.10 | 0.24 | 0.20 | -0.20 |
| 2015 | -0.07 | -0.41 | -0.70 | -1.31 | -2.26 | -0.41 | -0.70 |
| 2016 | -1.52 | 0.31 | 0.05 | 0.59 | -0.48 | 0.31 | 0.05 |
| 2017 | 0.61 | 0.02 | -0.21 | 1.32 | 0.58 | 0.02 | -0.21 |
| 2018 | -0.46 | -0.53 | -0.74 | 0.76 | -0.09 | -0.53 | -0.74 |
| 2019 | 0.27 | -0.69 | -0.91 | -1.80 | -2.55 | -0.69 | -0.91 |
| 2020 | -0.42 | 2.20 | 2.01 | 1.99 | 1.38 | 2.20 | 2.01 |
| 2021 | 0.64 | 0.29 | 0.06 | 0.08 | -0.64 | 0.29 | 0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.28

- Top 1% of name-days: 244% of the gross P&L (42% of the absolute contributions); top 10 names: 158%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.78% against 0.95%).
- Against the market: long side 1.60% a year (Sharpe 0.50), short side -0.69% (Sharpe -0.25; positive = its names lagged the market); long share 177%. Raw: long 9.45%, short -8.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -14% | -0.13% | -0.07 | 0.21 |
| mid | -1% | -0.01% | -0.00 | 0.26 |
| high | 115% | 1.10% | 0.44 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.989% | 103.8% | 983 |
| BTAI@2018-03-08 | BTAI | 0.351% | 36.8% | 441 |
| ZM@2019-04-18 | ZM | -0.316% | -33.2% | 441 |
| CLVS@2011-11-16 | CLVS | -0.283% | -29.7% | 1913 |
| PCG@2004-01-02 | PCG | -0.244% | -25.6% | 2517 |
| CVETV@2019-02-05 | CVET | 0.233% | 24.4% | 483 |
| VIR@2019-10-11 | VIR | 0.222% | 23.3% | 314 |
| TSLA@2010-06-29 | TSLA | 0.205% | 21.5% | 2517 |
| AMZN@2004-01-02 | AMZN | 0.179% | 18.8% | 2517 |
| RGNX@2015-09-17 | RGNX | 0.168% | 17.6% | 1048 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.05335 | 37.5% | 1.9995% | 21.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.01409 | 119.6% | 1.6849% | 17.7% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.02136 | 74.3% | 1.5876% | 16.7% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.02105 | 62.5% | 1.3164% | 13.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.01375 | 92.6% | -1.2733% | -13.4% |  |
| 2020-03-24 | NVAX@2004-01-02 | NVAX | 0.05897 | 18.7% | 1.1016% | 11.6% |  |
| 2018-05-02 | SNAP@2017-03-02 | SNAP | 0.04252 | -21.9% | -0.9329% | -9.8% |  |
| 2020-03-18 | NVAX@2004-01-02 | NVAX | 0.06854 | 12.1% | 0.8297% | 8.7% |  |
| 2018-09-19 | MJES@2005-01-26 | PTE | -0.04760 | 16.9% | -0.8049% | -8.5% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | 0.01234 | 58.5% | 0.7217% | 7.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: 95% of the gross P&L (53% of the absolute contributions); top 10 names: 186%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 2.26% against 2.14%).
- Against the market: long side 2.87% a year (Sharpe 0.42), short side -0.73% (Sharpe -0.10; positive = its names lagged the market); long share 134%. Raw: long 8.22%, short -6.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -72% | -1.54% | -0.42 | 0.18 |
| mid | 3% | 0.06% | 0.01 | 0.18 |
| high | 169% | 3.62% | 0.51 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LCC@2005-09-27 | AAL | 1.060% | 49.5% | 1752 |
| VRX@2004-01-02 | BHC | 0.823% | 38.4% | 1752 |
| WFR@2004-01-02 | SUNE | 0.685% | 32.0% | 499 |
| TCB@2004-01-02 |  | -0.652% | -30.5% | 1643 |
| GME@2004-01-02 | GME | 0.623% | 29.1% | 1583 |
| NVAX@2004-01-02 | NVAX | 0.529% | 24.7% | 718 |
| PAMT@2012-03-22 | HEAR | -0.510% | -23.8% | 634 |
| KSS@2004-01-02 | KSS | 0.481% | 22.4% | 1752 |
| ONCE@2015-01-30 |  | 0.480% | 22.4% | 646 |
| SGMS@2004-01-02 | SGMS | 0.473% | 22.1% | 1752 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-24 | LCC@2005-09-27 | AAL | 0.21943 | 35.8% | 7.8567% | 36.7% |  |
| 2014-11-18 | WFR@2004-01-02 | SUNE | 0.23056 | 29.3% | 6.7601% | 31.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.07211 | 92.6% | -6.6776% | -31.2% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | -0.12082 | -47.8% | 5.7700% | 27.0% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.14104 | 37.5% | 5.2866% | 24.7% |  |
| 2012-02-23 | PCS@2007-04-19 | PCS | 0.31099 | 13.8% | 4.2958% | 20.1% |  |
| 2017-12-11 | ONCE@2015-01-30 | ONCE | -0.11908 | -35.0% | 4.1641% | 19.5% |  |
| 2020-12-18 | FEYE@2013-09-20 | FEYE | -0.10381 | 33.7% | -3.5013% | -16.4% |  |
| 2021-06-10 | LBIO@2015-02-26 | IOVA | -0.28869 | 12.1% | -3.4967% | -16.4% |  |
| 2017-04-04 | SWN@2004-01-02 | SWN | 0.39325 | 8.9% | 3.4889% | 16.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.35 | -0.21 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **86,641**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
