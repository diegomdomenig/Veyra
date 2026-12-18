# r2_nw7_large_move_no_news_reversal__up_h21

Up leg only: minus z[k] of no-news moves with z[k] >= 2.5, decayed over 21 sessions, against every other universe name at 0 (a short of the unexplained spikes).

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **1.20** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 1.03 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 1.29 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2% / 14% / 9% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.07 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 88% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.92 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.65 |
| Sharpe, net, traded one session later | 0.61 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 0.91% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / 1.01% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.20 | 0.91 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.64 | 0.41 |
| residual Sharpe after momentum and reversal | 1.03 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 1.29 | 0.98 |
| rank IC x 100 | 0.01 | 0.16 |
| IC t-stat | 0.07 | 1.33 |
| P&L t-stat, gross, unsmoothed | 1.92 | 1.26 |
| Sharpe, gross, best-net half-life | 1.20 | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.65 | 0.52 |
| best-net half-life | 40 | 60 |
| style R² | 0.20 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 1.20 | **1.03** | 0.02 | 0.09 | 0.06 |
| unsmoothed (h0) | 0.64 | 0.24 | 0.05 | 0.31 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.02 | -0.02 | -0.06 | 0.06 | 0.25 | 0.08 | -0.22 | 0.18 | -0.18 | -0.03 | -0.05 | 0.09 | 0.01 | 0.13 | 0.20 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.64 | -0.53% | 1.76% | 13.9% |
| 2 | -0.07 | 0.68 | -0.14% | 1.31% | 10.4% |
| 5 | 0.10 | 0.80 | 0.19% | 1.05% | 8.3% |
| 10 | 0.33 | 1.00 | 0.54% | 0.83% | 6.6% |
| 20 | 0.55 | 1.17 | 0.81% | 0.64% | 5.1% |
| 40 | 0.65 | 1.20 | 0.91% | 0.52% | 4.1% |
| 60 | 0.64 | 1.15 | 0.92% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.02 | 0.02 | -0.05 | -0.05 | -0.04 | -0.04 | -0.01 | -0.03 | -0.05 | -0.03 | -0.06 | -0.05 | -0.04 | -0.04 | -0.07 | -0.15 | -0.21 | -0.15 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 2.02 | 1.31 | 2.00 | 0.60 | 2.02 | 1.31 |
| 2013 | 0.03 | 1.56 | 0.84 | 0.19 | -1.43 | 1.56 | 0.84 |
| 2014 | -0.37 | 1.99 | 1.22 | 1.14 | -0.11 | 1.99 | 1.22 |
| 2015 | 0.17 | 2.58 | 1.94 | 1.01 | -0.16 | 2.58 | 1.94 |
| 2016 | -0.09 | -0.96 | -1.44 | -1.16 | -2.22 | -0.96 | -1.44 |
| 2017 | -0.21 | 0.91 | 0.31 | -0.49 | -1.55 | 0.91 | 0.31 |
| 2018 | -0.11 | 0.83 | 0.15 | 1.30 | 0.05 | 0.83 | 0.15 |
| 2019 | -0.10 | 1.80 | 1.25 | 1.31 | 0.40 | 1.80 | 1.25 |
| 2020 | 0.01 | 1.52 | 1.12 | 0.74 | 0.27 | 1.52 | 1.12 |
| 2021 | 0.62 | 1.00 | 0.56 | 1.14 | 0.36 | 1.00 | 0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 1.20

- Top 1% of name-days: 2% of the gross P&L (14% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.29 (return a year 1.73% against 1.68%).
- Against the market: long side 0.67% a year (Sharpe 0.96), short side 1.01% (Sharpe 0.93; positive = its names lagged the market); long share 40%. Raw: long 8.53%, short -6.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.49% | 0.54 | 0.37 |
| mid | 47% | 0.78% | 0.96 | 0.34 |
| high | 24% | 0.40% | 0.52 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.047% | -2.8% | 2285 |
| GERN@2004-01-02 | GERN | 0.046% | 2.7% | 81 |
| NLNK@2011-11-11 | NLNK | 0.042% | 2.5% | 1049 |
| NVAX@2004-01-02 | NVAX | 0.042% | 2.5% | 985 |
| MSTR@2004-01-02 | MSTR | -0.040% | -2.4% | 2517 |
| SGRY@2015-10-01 | SGRY | -0.039% | -2.4% | 464 |
| AVII@2004-01-02 | SRPT | 0.038% | 2.2% | 2328 |
| ICPT@2012-10-11 | ICPT | 0.037% | 2.2% | 2014 |
| RIG@2004-01-02 | RIG | 0.034% | 2.0% | 1950 |
| GMRK@2004-01-02 | GLF | 0.034% | 2.0% | 1007 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00458 | -62.9% | 0.2882% | 1.7% |  |
| 2012-11-05 | NTE@2004-01-02 | NTE | -0.00672 | 41.2% | -0.2768% | -1.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00160 | 172.2% | -0.2754% | -1.6% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00234 | 106.0% | -0.2479% | -1.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00280 | -81.2% | 0.2277% | 1.4% | yes |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | -0.00434 | 51.3% | -0.2223% | -1.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00146 | 134.8% | -0.1973% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00097 | 193.5% | -0.1875% | -1.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00160 | 114.4% | -0.1827% | -1.1% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00157 | 109.7% | -0.1724% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.64

- Top 1% of name-days: -127% of the gross P&L (22% of the absolute contributions); top 10 names: -37%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 1.75% against 1.47%).
- Against the market: long side 0.47% a year (Sharpe 0.43), short side 1.02% (Sharpe 0.46; positive = its names lagged the market); long share 31%. Raw: long 8.32%, short -6.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.40% | 0.27 | 0.40 |
| mid | 60% | 0.88% | 0.70 | 0.34 |
| high | 13% | 0.19% | 0.19 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.106% | -7.2% | 1742 |
| AMC@2013-12-18 | AMC | -0.096% | -6.5% | 1491 |
| ZGNX@2010-11-23 | ZGNX | -0.065% | -4.4% | 1574 |
| BLDP@2004-01-02 | BLDP | -0.062% | -4.2% | 525 |
| CVT@2013-08-09 |  | -0.062% | -4.2% | 295 |
| MYOK@2015-10-29 |  | -0.061% | -4.2% | 797 |
| PRTA@2012-12-21 | PRTA | 0.061% | 4.1% | 1911 |
| MSTR@2004-01-02 | MSTR | -0.056% | -3.8% | 2517 |
| BE@2018-07-25 | BE | -0.053% | -3.6% | 547 |
| TGH@2007-10-10 | TGH | -0.050% | -3.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00509 | 230.9% | -1.1753% | -8.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00548 | 193.5% | -1.0608% | -7.2% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00915 | 65.4% | -0.5982% | -4.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00345 | 172.2% | -0.5949% | -4.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00496 | 95.2% | -0.4725% | -3.2% |  |
| 2021-04-26 | MVIS@2004-01-02 | MVIS | -0.00916 | 47.1% | -0.4317% | -2.9% |  |
| 2020-05-11 | MYOK@2015-10-29 | MYOK | -0.00671 | 58.6% | -0.3933% | -2.7% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00457 | 85.3% | -0.3896% | -2.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00453 | -84.5% | 0.3831% | 2.6% | yes |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00497 | 68.1% | -0.3380% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.14 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **53,104**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
