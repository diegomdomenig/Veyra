# r2_an79_sr_confirmed_move__net

As main with brokers against the move counted: x = s clip(conf, -5, 5) / 2 where |conf| >= 2.

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.38 / -0.20 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.64 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -18% / 18% / -6% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.77 |
| IC t-stat (Newey-West, 10 lags) | 2.46 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0042 / 3.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.47 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / 0.17% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.60 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | 0.15 | 0.06 |
| residual Sharpe after momentum and reversal | 0.38 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.66 |
| rank IC x 100 | 0.13 | 0.20 |
| IC t-stat | 2.46 | 3.11 |
| P&L t-stat, gross, unsmoothed | 0.47 | 0.18 |
| Sharpe, gross, best-net half-life | 0.60 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.31 |
| best-net half-life | 40 | 60 |
| style R² | 0.21 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.61 | **0.38** | 0.16 | 0.09 | 0.14 |
| unsmoothed (h0) | 0.15 | -0.20 | 0.20 | 0.23 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.10 | 0.16 | -0.05 | 0.00 | 0.06 | 0.36 | -0.16 | 0.23 | -0.02 | -0.19 | -0.11 | -0.08 | -0.09 | 0.22 | 0.21 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.97 | 0.15 | -2.92% | 3.11% | 24.7% |
| 2 | -0.64 | 0.15 | -1.81% | 1.97% | 15.7% |
| 5 | -0.36 | 0.30 | -0.91% | 1.43% | 11.4% |
| 10 | -0.10 | 0.47 | -0.23% | 1.04% | 8.3% |
| 20 | 0.14 | 0.61 | 0.28% | 0.73% | 5.8% |
| 40 | 0.21 | 0.60 | 0.41% | 0.54% | 4.3% |
| 60 | 0.18 | 0.55 | 0.35% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.15 | 0.14 | 0.11 | 0.10 | 0.11 | 0.11 | 0.10 | 0.13 | 0.16 | 0.14 | 0.15 | 0.14 | 0.18 | 0.17 | 0.12 | 0.11 | 0.09 | 0.11 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 1.38 | 0.86 | 0.16 | -1.11 | 1.21 | 0.81 |
| 2013 | 0.04 | 1.74 | 1.02 | -0.09 | -1.58 | 1.72 | 1.11 |
| 2014 | 0.10 | 0.41 | -0.05 | -0.70 | -1.99 | 0.44 | 0.04 |
| 2015 | -0.20 | 0.41 | -0.09 | -0.72 | -1.95 | 0.35 | -0.07 |
| 2016 | 0.28 | 0.04 | -0.43 | 0.73 | -0.26 | -0.23 | -0.64 |
| 2017 | 0.08 | 0.46 | -0.09 | 0.61 | -0.70 | 0.55 | 0.06 |
| 2018 | 0.13 | 2.34 | 1.81 | -0.88 | -2.25 | 2.14 | 1.70 |
| 2019 | 0.24 | -0.77 | -1.24 | 0.05 | -1.18 | -0.85 | -1.23 |
| 2020 | -0.03 | 0.27 | -0.14 | -0.30 | -1.04 | 0.45 | 0.07 |
| 2021 | 0.60 | 0.63 | 0.27 | 2.17 | 1.18 | 0.85 | 0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.61

- Top 1% of name-days: -18% of the gross P&L (18% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.29% against 1.27%).
- Against the market: long side 1.03% a year (Sharpe 0.52), short side 0.22% (Sharpe 0.14; positive = its names lagged the market); long share 82%. Raw: long 8.90%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.13% | 0.17 | 0.14 |
| mid | 32% | 0.41% | 0.36 | 0.33 |
| high | 58% | 0.73% | 0.50 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.111% | 8.8% | 2517 |
| AVII@2004-01-02 | SRPT | -0.110% | -8.7% | 2323 |
| SOLR@2008-07-24 |  | 0.100% | 7.9% | 438 |
| CWEI@2004-01-02 |  | -0.071% | -5.6% | 1194 |
| URBN@2004-01-02 | URBN | -0.064% | -5.1% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.052% | 4.1% | 2006 |
| FB@2012-05-18 | FB | 0.050% | 3.9% | 2122 |
| EDMC@2009-10-02 | EDMC | -0.047% | -3.7% | 147 |
| ESPR@2013-06-26 | ESPR | -0.046% | -3.6% | 1650 |
| SAM@2004-01-02 | SAM | -0.045% | -3.5% | 2384 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00589 | -92.8% | 0.5466% | 4.3% | yes |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00467 | 74.1% | -0.3463% | -2.7% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00565 | -55.0% | 0.3105% | 2.5% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00599 | 51.2% | -0.3071% | -2.4% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00549 | -51.9% | 0.2844% | 2.2% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00358 | 74.6% | -0.2667% | -2.1% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.00575 | -44.4% | 0.2554% | 2.0% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00341 | 69.2% | 0.2358% | 1.9% |  |
| 2016-04-15 | PTCT@2013-06-20 | PTCT | -0.00538 | 43.2% | -0.2323% | -1.8% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.00600 | -38.1% | -0.2283% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.15

- Top 1% of name-days: -384% of the gross P&L (14% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.55% against 0.44%).
- Against the market: long side 0.59% a year (Sharpe 0.21), short side -0.13% (Sharpe -0.05; positive = its names lagged the market); long share 128%. Raw: long 8.45%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.21% | 0.16 | 0.14 |
| mid | -21% | -0.09% | -0.05 | 0.33 |
| high | 73% | 0.32% | 0.15 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.283% | -64.4% | 734 |
| SPLK@2012-04-19 | SPLK | -0.126% | -28.7% | 666 |
| TSLA@2010-06-29 | TSLA | 0.106% | 24.0% | 471 |
| FTCH@2018-09-21 | FTCH | 0.104% | 23.7% | 130 |
| SPWRA@2008-09-30 | SPWR | 0.102% | 23.2% | 982 |
| FD@2004-01-02 | M | -0.100% | -22.8% | 662 |
| SOLR@2008-07-24 |  | 0.099% | 22.5% | 160 |
| BCEI@2011-12-15 | BCEI | 0.089% | 20.2% | 410 |
| P@2011-06-15 |  | -0.086% | -19.7% | 439 |
| EAT@2004-01-02 | EAT | 0.080% | 18.2% | 822 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-02 | AVII@2004-01-02 | SRPT | -0.02881 | 26.3% | -0.7574% | -17.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00809 | -92.8% | 0.7506% | 17.1% | yes |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | -0.01710 | 35.7% | -0.6108% | -13.9% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00914 | -62.2% | -0.5678% | -12.9% |  |
| 2016-04-28 | AVII@2004-01-02 | SRPT | -0.02867 | 19.5% | -0.5584% | -12.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00737 | 74.6% | -0.5495% | -12.5% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.01365 | -38.1% | -0.5195% | -11.8% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01009 | -51.5% | 0.5192% | 11.8% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.01120 | 45.6% | -0.5110% | -11.6% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00587 | -86.4% | -0.5070% | -11.5% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.18 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **94,411**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
