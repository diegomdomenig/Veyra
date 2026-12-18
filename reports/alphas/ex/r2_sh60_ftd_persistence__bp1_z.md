# r2_sh60_ftd_persistence__bp1_z

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; threshold c = 0.01%, z transform.

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.57 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.66 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -108% / 19% / -42% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.30 |
| IC t-stat (Newey-West, 10 lags) | -1.03 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 32% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 1.18% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / 1.16% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.29 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.39 | 0.22 |
| residual Sharpe after momentum and reversal | 0.57 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.40 |
| rank IC x 100 | -0.12 | 0.35 |
| IC t-stat | -1.03 | 3.44 |
| P&L t-stat, gross, unsmoothed | 1.09 | 0.61 |
| Sharpe, gross, best-net half-life | 0.59 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.53 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.59 | **0.57** | -0.02 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.39 | 0.33 | 0.00 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.02 | -0.41 | 0.03 | 0.15 | -0.60 | -0.04 | -0.08 | 0.07 | 0.16 | 0.01 | 0.13 | 0.26 | 0.10 | -0.13 | 0.53 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 0.39 | -0.40% | 1.24% | 9.8% |
| 2 | -0.04 | 0.41 | -0.10% | 1.02% | 8.1% |
| 5 | 0.06 | 0.43 | 0.17% | 0.81% | 6.5% |
| 10 | 0.15 | 0.46 | 0.45% | 0.63% | 5.0% |
| 20 | 0.27 | 0.52 | 0.80% | 0.50% | 4.0% |
| 40 | 0.34 | 0.56 | 1.05% | 0.42% | 3.4% |
| 60 | 0.38 | 0.59 | 1.18% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.12 | -0.14 | -0.13 | -0.10 | -0.08 | -0.10 | -0.08 | -0.07 | -0.06 | -0.06 | -0.09 | -0.11 | -0.11 | -0.13 | -0.13 | -0.13 | -0.15 | -0.15 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | 1.24 | 0.97 | 1.37 | 0.67 | 1.24 | 0.97 |
| 2013 | -0.29 | 0.05 | -0.22 | 0.68 | 0.01 | 0.05 | -0.22 |
| 2014 | 0.03 | 3.45 | 3.18 | 3.51 | 2.82 | 3.45 | 3.18 |
| 2015 | -0.57 | 1.65 | 1.36 | 1.81 | 1.13 | 1.65 | 1.36 |
| 2016 | 0.36 | 2.00 | 1.74 | 0.80 | 0.17 | 2.00 | 1.74 |
| 2017 | -0.05 | 0.20 | -0.06 | -0.66 | -1.32 | 0.20 | -0.06 |
| 2018 | 0.08 | 0.67 | 0.38 | 1.29 | 0.48 | 0.67 | 0.38 |
| 2019 | -0.05 | -0.06 | -0.36 | 0.49 | -0.18 | -0.06 | -0.36 |
| 2020 | -0.36 | -1.89 | -2.08 | -2.12 | -2.56 | -1.89 | -2.08 |
| 2021 | -0.15 | 0.77 | 0.65 | -0.06 | -0.37 | 0.77 | 0.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.59

- Top 1% of name-days: -108% of the gross P&L (19% of the absolute contributions); top 10 names: -42%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.97% against 1.83%).
- Against the market: long side 0.66% a year (Sharpe 0.43), short side 1.16% (Sharpe 0.36; positive = its names lagged the market); long share 36%. Raw: long 8.53%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 143% | 2.61% | 0.96 | 0.36 |
| mid | 17% | 0.30% | 0.19 | 0.34 |
| high | -59% | -1.09% | -0.54 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.177% | -9.7% | 2517 |
| AVII@2004-01-02 | SRPT | -0.094% | -5.1% | 2328 |
| W@2014-10-02 | W | -0.093% | -5.1% | 1574 |
| STRP@2013-08-01 |  | -0.093% | -5.1% | 565 |
| SPWRA@2008-09-30 | SPWR | -0.093% | -5.1% | 2331 |
| Z@2011-07-20 | Z | -0.081% | -4.4% | 2391 |
| DDS@2004-01-02 | DDS | -0.073% | -4.0% | 2517 |
| X@2004-01-02 | X | -0.071% | -3.9% | 2517 |
| LCC@2005-09-27 | AAL | -0.068% | -3.7% | 2516 |
| ESPR@2013-06-26 | ESPR | 0.066% | 3.6% | 1762 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00161 | 295.4% | 0.4758% | 2.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00274 | 168.1% | -0.4601% | -2.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00225 | 199.7% | -0.4497% | -2.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00258 | 171.6% | -0.4434% | -2.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00132 | 281.1% | 0.3723% | 2.0% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00390 | 72.5% | -0.2828% | -1.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00182 | 151.2% | -0.2759% | -1.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00289 | -92.8% | 0.2684% | 1.5% | yes |
| 2020-03-26 | TLRY@2018-07-19 | TLRY | -0.00421 | 56.7% | -0.2389% | -1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00101 | 230.9% | 0.2332% | 1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.39

- Top 1% of name-days: -273% of the gross P&L (19% of the absolute contributions); top 10 names: -78%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.42% against 1.09%).
- Against the market: long side 0.36% a year (Sharpe 0.24), short side 0.70% (Sharpe 0.23; positive = its names lagged the market); long share 34%. Raw: long 8.23%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 174% | 1.88% | 0.82 | 0.35 |
| mid | 5% | 0.05% | 0.04 | 0.35 |
| high | -79% | -0.85% | -0.46 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.134% | -12.3% | 2517 |
| AVII@2004-01-02 | SRPT | -0.111% | -10.2% | 2328 |
| CWEI@2004-01-02 |  | -0.096% | -8.8% | 1340 |
| GME@2004-01-02 | GME | -0.083% | -7.7% | 2252 |
| W@2014-10-02 | W | -0.081% | -7.5% | 1574 |
| STRP@2013-08-01 |  | -0.077% | -7.1% | 565 |
| SPWRA@2008-09-30 | SPWR | -0.074% | -6.8% | 2331 |
| NVAX@2004-01-02 | NVAX | -0.072% | -6.7% | 985 |
| TDSC@2004-01-02 | DDD | -0.059% | -5.5% | 2434 |
| NTLA@2016-05-06 | NTLA | -0.058% | -5.3% | 1048 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00326 | 193.5% | -0.6306% | -5.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00357 | 171.6% | -0.6131% | -5.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00248 | 172.2% | -0.4279% | -3.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00330 | 124.5% | -0.4112% | -3.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00137 | 295.4% | 0.4036% | 3.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00191 | 199.7% | -0.3818% | -3.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00215 | 168.1% | -0.3610% | -3.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00262 | 130.0% | -0.3407% | -3.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00189 | 151.2% | -0.2864% | -2.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00277 | 97.6% | -0.2702% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.04 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **72,466**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
