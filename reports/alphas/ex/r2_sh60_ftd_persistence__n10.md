# r2_sh60_ftd_persistence__n10

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; W = 10 settlement dates, about the latest file (catalogue variant).

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.64 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.72 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -76% / 19% / -44% |
| rank IC (1 session ahead), mean | -0.0039 |
| IC information ratio, annualised | -0.69 |
| IC t-stat (Newey-West, 10 lags) | -2.34 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 88% |
| event IC (scored names only), mean / t-stat | -0.0148 / -5.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.42 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 1.30% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / 1.52% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.33 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.12 | 0.07 |
| residual Sharpe after momentum and reversal | 0.64 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.44 |
| rank IC x 100 | -0.39 | -0.01 |
| IC t-stat | -2.34 | -0.07 |
| P&L t-stat, gross, unsmoothed | 0.34 | 0.19 |
| Sharpe, gross, best-net half-life | 0.65 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.54 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.65 | **0.64** | -0.01 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.12 | 0.03 | 0.01 | 0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.02 | -0.39 | 0.01 | 0.17 | -0.63 | -0.03 | -0.07 | 0.07 | 0.14 | 0.02 | 0.10 | 0.23 | 0.08 | -0.11 | 0.54 | 0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | 0.12 | -1.43% | 1.46% | 11.6% |
| 2 | -0.49 | 0.17 | -1.17% | 1.32% | 10.4% |
| 5 | -0.28 | 0.26 | -0.69% | 1.09% | 8.7% |
| 10 | -0.04 | 0.38 | -0.12% | 0.86% | 6.8% |
| 20 | 0.19 | 0.51 | 0.54% | 0.65% | 5.2% |
| 40 | 0.35 | 0.61 | 1.07% | 0.52% | 4.1% |
| 60 | 0.42 | 0.65 | 1.30% | 0.47% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.39 | -0.36 | -0.36 | -0.37 | -0.36 | -0.33 | -0.32 | -0.33 | -0.33 | -0.32 | -0.32 | -0.34 | -0.33 | -0.36 | -0.37 | -0.38 | -0.43 | -0.42 | -0.42 | -0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.41 | 1.43 | 1.17 | 1.63 | 0.83 | 1.43 | 1.17 |
| 2013 | -0.44 | 0.30 | -0.01 | 0.27 | -0.66 | 0.30 | -0.01 |
| 2014 | -0.39 | 3.27 | 2.96 | 2.65 | 1.54 | 3.27 | 2.96 |
| 2015 | -0.94 | 2.31 | 1.98 | 1.36 | 0.38 | 2.31 | 1.98 |
| 2016 | 0.10 | 1.82 | 1.54 | 1.26 | 0.39 | 1.82 | 1.54 |
| 2017 | -0.38 | 0.41 | 0.12 | -0.69 | -1.55 | 0.41 | 0.12 |
| 2018 | -0.01 | 0.48 | 0.16 | 1.01 | 0.06 | 0.48 | 0.16 |
| 2019 | -0.34 | 1.27 | 0.96 | -0.50 | -1.35 | 1.27 | 0.96 |
| 2020 | -0.24 | -2.30 | -2.50 | -2.12 | -2.68 | -2.30 | -2.50 |
| 2021 | -0.85 | 0.62 | 0.49 | -0.65 | -1.14 | 0.62 | 0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.65

- Top 1% of name-days: -76% of the gross P&L (19% of the absolute contributions); top 10 names: -44%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 2.15% against 2.03%).
- Against the market: long side 0.50% a year (Sharpe 0.31), short side 1.52% (Sharpe 0.46; positive = its names lagged the market); long share 25%. Raw: long 8.37%, short -6.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 144% | 2.93% | 0.99 | 0.35 |
| mid | 15% | 0.31% | 0.18 | 0.35 |
| high | -60% | -1.21% | -0.57 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.155% | -7.6% | 2517 |
| AVII@2004-01-02 | SRPT | -0.125% | -6.2% | 2328 |
| STRP@2013-08-01 |  | -0.097% | -4.8% | 565 |
| W@2014-10-02 | W | -0.082% | -4.0% | 1574 |
| GME@2004-01-02 | GME | -0.079% | -3.9% | 2285 |
| X@2004-01-02 | X | -0.078% | -3.9% | 2517 |
| SPWRA@2008-09-30 | SPWR | -0.076% | -3.7% | 2331 |
| BLNK@2018-02-14 | BLNK | -0.074% | -3.7% | 336 |
| NVAX@2004-01-02 | NVAX | -0.067% | -3.3% | 985 |
| LCC@2005-09-27 | AAL | -0.065% | -3.2% | 2516 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00306 | 199.7% | -0.6102% | -3.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00443 | 110.5% | -0.4897% | -2.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00145 | 295.4% | 0.4275% | 2.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00147 | 281.1% | 0.4132% | 2.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00223 | 171.6% | -0.3821% | -1.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00213 | 168.1% | -0.3580% | -1.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00223 | 151.2% | -0.3372% | -1.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00191 | 140.1% | 0.2679% | 1.3% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00364 | 72.5% | -0.2643% | -1.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00319 | -81.2% | 0.2589% | 1.3% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.12

- Top 1% of name-days: -1328% of the gross P&L (18% of the absolute contributions); top 10 names: -196%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.39% against 0.27%).
- Against the market: long side 0.00% a year (Sharpe 0.00), short side 0.24% (Sharpe 0.08; positive = its names lagged the market); long share 0%. Raw: long 7.87%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 608% | 1.66% | 0.80 | 0.32 |
| mid | -187% | -0.51% | -0.38 | 0.36 |
| high | -321% | -0.88% | -0.54 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.105% | -38.3% | 2328 |
| TSLA@2010-06-29 | TSLA | -0.084% | -30.7% | 2517 |
| SPWRA@2008-09-30 | SPWR | -0.064% | -23.4% | 2331 |
| CVM@2004-01-02 | CVM | -0.060% | -22.0% | 588 |
| Z@2011-07-20 | Z | -0.059% | -21.7% | 2391 |
| STRP@2013-08-01 |  | -0.059% | -21.5% | 565 |
| SOLR@2008-07-24 |  | 0.058% | 21.2% | 506 |
| IPOA@2017-09-29 | SPCE | -0.056% | -20.6% | 545 |
| NVAX@2004-01-02 | NVAX | -0.055% | -20.3% | 985 |
| ANF@2004-01-02 | ANF | -0.052% | -19.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00283 | 193.5% | -0.5475% | -20.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00257 | 199.7% | -0.5139% | -18.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00243 | 172.2% | -0.4184% | -15.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00105 | 295.4% | 0.3114% | 11.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00200 | 151.2% | -0.3017% | -11.1% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00333 | 77.5% | -0.2582% | -9.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00218 | 110.5% | -0.2407% | -8.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00245 | 97.6% | -0.2395% | -8.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00142 | 168.1% | -0.2394% | -8.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00237 | -92.8% | 0.2198% | 8.1% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.39 | -0.30 | -0.25 |

## Trials

Trials in this window, every evaluation counted: **71,087**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
